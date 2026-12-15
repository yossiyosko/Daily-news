// Encrypts the personal part of the daily page for the approved devices.
// usage: node encrypt_personal.mjs <edition-date> <personal.json> <devices.json> <edition.json to update>
// devices.json: [{"code":"ABCD-1234","x":"...","y":"..."}]  (public keys only)
import {webcrypto as C} from 'node:crypto';
import fs from 'node:fs';
const [,,date,pPath,dPath,ePath]=process.argv;
if(!/^\d{4}-\d{2}-\d{2}$/.test(date||'')||!ePath){console.error('usage: node encrypt_personal.mjs <date> <personal.json> <devices.json> <edition.json>');process.exit(2)}
const S=C.subtle,enc=new TextEncoder();
const b64u=b=>Buffer.from(b).toString('base64url');
async function fp(x,y){const h=new Uint8Array(await S.digest('SHA-256',enc.encode(x+'.'+y)));const s=Buffer.from(h.slice(0,4)).toString('hex').toUpperCase();return s.slice(0,4)+'-'+s.slice(4)}
const personal=JSON.parse(fs.readFileSync(pPath,'utf8'));
let devices=[];try{devices=JSON.parse(fs.readFileSync(dPath,'utf8'))}catch(e){}
const cek=C.getRandomValues(new Uint8Array(32));
const ck=await S.importKey('raw',cek,'AES-GCM',false,['encrypt']);
const iv=C.getRandomValues(new Uint8Array(12));
const ct=await S.encrypt({name:'AES-GCM',iv,additionalData:enc.encode(date)},ck,enc.encode(JSON.stringify(personal)));
const keys=[];
for(const d of devices){
  if(await fp(d.x,d.y)!==d.code){console.error('skip: code does not match key',d.code);continue}
  const pub=await S.importKey('jwk',{kty:'EC',crv:'P-256',x:d.x,y:d.y,ext:true},{name:'ECDH',namedCurve:'P-256'},false,[]);
  const eph=await S.generateKey({name:'ECDH',namedCurve:'P-256'},true,['deriveBits']);
  const ej=await S.exportKey('jwk',eph.publicKey);
  const bits=await S.deriveBits({name:'ECDH',public:pub},eph.privateKey,256);
  const hk=await S.importKey('raw',bits,'HKDF',false,['deriveKey']);
  const wk=await S.deriveKey({name:'HKDF',hash:'SHA-256',salt:enc.encode(date),info:enc.encode('daily-news-personal-v1')},hk,{name:'AES-GCM',length:256},false,['encrypt']);
  const wiv=C.getRandomValues(new Uint8Array(12));
  const w=await S.encrypt({name:'AES-GCM',iv:wiv},wk,cek);
  keys.push({code:d.code,ex:ej.x,ey:ej.y,iv:b64u(wiv),wk:b64u(w)});
}
const ed=JSON.parse(fs.readFileSync(ePath,'utf8'));
if(ed.edition!==date){console.error('edition date mismatch',ed.edition,date);process.exit(3)}
ed.personal={v:1,iv:b64u(iv),ct:b64u(ct),keys};
fs.writeFileSync(ePath,JSON.stringify(ed,null,1));
console.log('personal part encrypted for',keys.length,'device(s)');
