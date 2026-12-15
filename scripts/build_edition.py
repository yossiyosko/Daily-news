import json, sys
def st(id,t,h,p,d,s,img):
    return {"id":id,"t":t,"h":h,"p":p,"d":d,"s":s,"img":img}
def im(u,by,frm,link,alt=""):
    return {"u":u,"by":by,"from":frm,"link":link,"alt":alt}
YNET1="https://www.ynet.co.il/news/article/hkmoc11sexg"
C14="https://www.c14.co.il/article/1838917"
AJ1="https://www.aljazeera.com/news/2026/12/15/netanyahu-mobilises-supporters-against-israels-new-eisenkot"
I24="https://www.i24news.tv/en/news/israel/politics/artc-we-are-just-getting-started-netanyahu-declares-after-major-right-wing-protests-in-tel-aviv"
INN="https://www.israelnationalnews.com/news/438401"
TOI_SHAS="https://www.timesofisrael.com/liveblog_entry/shas-spiritual-leader-who-had-reportedly-pushed-for-joining-government-now-rules-this-out/"
TOI_LIVE="https://www.timesofisrael.com/liveblog-december-15-2026/"
EN_IRAN="https://www.euronews.com/2026/12/15/iran-threatens-us-warships-as-it-says-blockade-breaking-has-begun"
IW="https://iranwire.com/en/news/161599-rezaei-iran-has-begun-to-break-us-naval-blockade/"
NAT="https://www.thenationalnews.com/news/us/2026/12/15/trump-xi-g20-miami/"
AJ2="https://aljazeera.com/economy/2026/12/13/trump-sets-a-back-to-basics-approach-for-g20-summit"
GT="https://www.globaltimes.cn/page/202612/1376172.shtml"
SCMP1="https://scmp.com/news/us/article/3377911/xi-jinping-lands-miami-g20-fourth-trump-meeting-takes-centre-stage"
JA="https://www.juedische-allgemeine.de/israel/kommt-wieder-licht-in-die-beziehungen-zwischen-israel-und-der-eu/"
OAI="https://openai.com/index/meet-skydive/"
NEU="https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-15-2026/"
DEC="https://the-decoder.com/googles-new-gemini-agent-and-gemini-4-live-turn-ai-into-an-autonomous-assistant/"
TR="https://www.techrepublic.com/article/news-uk-cma-meta-whatsapp-rival-ai-agents-emea/"
VB="https://venturebeat.com/technology/deepseek-v4-1-flash-1214-arrives-as-open-weights-under-mit-license-with-autonomous-desktop-control"
MR="https://www.macrumors.com/2026/12/14/apple-intelligence-china-ios-27-3-2/"
TN="https://technode.com/2026/12/15/kling-launches-4-5-preview-with-45-second-videos-and-lower-cost-draft-mode/"
TIDE="https://tidenews.com.cn/news.html?id=3607184"
SCMP2="https://www.scmp.com/news/people-culture/trending-china/article/3374598/chinese-siblings-build-430-step-sky-ladder-elderly-mother-who-refuses-live-city"
DD="https://www.devdiscourse.com/article/science-environment/3992891-keralas-orchid-rescue-what-it-takes-to-save-native-plants-from-road-expansion"
CC="https://www.chess.com/news/view/2026-fide-world-chess-championship-game-13"
WPXI="https://www.wpxi.com/news/trending/time-person-year-who-is-anthropic-ceo-dario-amodei/ODYT3IOMOFDQRFL5RDNLDONSGE/"
GR="https://greekreporter.com/2026/12/10/submerged-bronze-age-city-israel/"

S=[
st("p1","politics",
"ממשלת איזנקוט בשבוע הראשון: הימין יוצא לרחובות, נתניהו: “רק התחלנו”",
"""הכנסת אישרה ביום חמישי (11.12) את ממשלת גדי איזנקוט, ונתניהו עבר לאופוזיציה. במוצאי שבת הפגינו אלפים בצומת קפלן בתל אביב נגד הממשלה, וחלקם חסמו את איילון כחמש שעות עד שהמשטרה פיזרה אותם במכת״זים, פרשים ורימוני הלם. לפי ynet נעצרו 30 ונפצעו חמישה שוטרים. ביום שלישי התכנס לראשונה הקבינט המדיני-ביטחוני החדש, ואיזנקוט צפוי להיפגש עם טראמפ בארה״ב בשבוע הבא.""",
"""ערוץ 14 מדבר על “עשרות אלפים” נגד “ממשלת ההונאה”, מדגיש שהממשלה עברה 58–50 בלי רוב של חברי כנסת יהודים, וטוען שהמשטרה אוכפת רק על הימין. ynet ואל-ג׳זירה (קטאר) מדגישים את האלימות: קריאות “מוות לערבים”, תקיפת עיתונאים ונהג ערבי, ולפי אל-ג׳זירה גם התקהלות מול ביתו של מנסור עבאס ויותר מ-40 עצורים בסוף השבוע. i24NEWS מביא את נתניהו שאמר שהמאבק יהיה “נחוש, אבל בלי אלימות”.""",
[["ערוץ 14",C14],["ynet",YNET1],["i24NEWS",I24],["ערוץ 7 (באנגלית)",INN],["Al Jazeera",AJ1],["Times of Israel",TOI_LIVE]],
[im("https://ynet-pic1.yit.co.il/picserver6/crop_images/2026/12/12/HyigxSixXl/HyigxSixXl_0_0_850_479_0_large.jpg","REUTERS/Gal Treister","ynet",YNET1,"מפגינים בתל אביב"),
 im("https://www.aljazeera.com/wp-content/uploads/2026/12/wide-1212-israel-protests-1797130218.png?resize=1920%2C1080&quality=80","Reuters","Al Jazeera",AJ1,"מכת״זית בתל אביב"),
 im("https://www.c14.co.il/wp-content/uploads/2026/12/%D7%A9%D7%9C%D7%95%D7%9E%D7%99%D7%97%D7%99-%D7%A2%D7%99%D7%A6%D7%95%D7%91%D7%99%D7%9D-2-87-1-1200x630.jpg","","ערוץ 14",C14),
 im("https://cdn.i24news.tv/uploads/45/c4/c3/12/21/5b/4b/a9/2f/21/34/ae/d8/00/b9/03/45c4c312215b4ba92f2134aed800b903.png","","i24NEWS",I24,"טראמפ ואיזנקוט")]),
st("p2","politics",
"הרב יצחק יוסף: ש״ס לא תיכנס לממשלת איזנקוט",
"""הראשון לציון לשעבר, הרב יצחק יוסף, המנהיג הרוחני של ש״ס, אמר בשיעורו השבועי שהתנועה לא תצטרף לממשלה שנשענת על יהודים רפורמים ועל “תומכי טרור”. זה קרה אחרי דיווחים מאותו יום שהוא לחץ על אריה דרעי להצטרף, ולפי הדיווחים דרעי סירב והתחייב להמשיך בברית עם נתניהו. ביולי עוד הביע הרב יוסף פתיחות לשותפות עם איזנקוט.""",
"""את דברי הרב קראתי בטיימס אוף ישראל, שמצטט את התקשורת בעברית. לפי ערוץ 14, דגל התורה דווקא נמנית על מי שהממשלה נשענת עליהם.""",
[["Times of Israel",TOI_SHAS],["ערוץ 14",C14]],
[im("https://static-cdn.toi-media.com/www/uploads/2026/11/F261024CG12.jpg","Chaim Goldberg/Flash90","Times of Israel",TOI_SHAS,"הרב יצחק יוסף בשיעורו")]),
st("p3","politics",
"איראן: “התחלנו לשבור את המצור האמריקני”",
"""מוחסן רזאי, מזכיר המועצה העליונה לביטחון לאומי של איראן, אמר בטלוויזיה הממלכתית ביום שני שהכוחות קיבלו “פקודה ראשונה” לשבור את המצור הימי של ארה״ב על נמלי איראן, ושספינות מלחמה אמריקניות שיעברו מרחק מסוים יותקפו. הוא איים לפגוע בבסיסים של ארה״ב או ישראל “בכל מקום” אם יותקפו, ואמר שעוד לא ענה למכתב של סגן הנשיא ונס על חידוש המגעים. לפי פיקוד המרכז האמריקני, מאז שהמצור חודש ב-14 ביולי הוסטו 170 ספינות סוחר, ויותר מ-4,500 עברו במצר הורמוז בליווי אמריקני.""",
"""רזאי לא פירט מה המרחק ומה כבר נעשה בפועל. IranWire, אתר של גולים איראנים, מדגיש שאין אימות לטענות. יורוניוז מביא לצדן את נתוני הצבא האמריקני ואת טראמפ שאמר שלאיראן “לא יהיה נשק גרעיני”.""",
[["Euronews",EN_IRAN],["IranWire",IW],["Times of Israel",TOI_LIVE]],
[im("https://images.euronews.com/articles/stories/10/03/44/78/1200x675_cmsv2_65007b4d-aeb2-5acf-81f1-a6a32e40779d-10034478.jpg","תקשורת איראנית","Euronews",EN_IRAN,"מוחסן רזאי"),
 im("https://static.prod.iranwire.com/_versions_jpeg/articleslide/%D9%85%D8%AD%D8%B3%D9%86-%D8%B1%D8%B6%D8%A7%DB%8C%DB%8C_fkvt__v1024x512__box_0%2C0%2C1488%2C782.jpeg","","IranWire",IW,"מוחסן רזאי")]),
st("p4","politics",
"פסגת G20 במיאמי: טראמפ וסי נפגשים, אירופה תוקפת את פוטין",
"""פסגת קבוצת ה-20 נערכה ב-14 וב-15 בדצמבר באתר הגולף של טראמפ בדורל שבמיאמי. טראמפ דחף לייצור אנרגיה ולבינה מלאכותית והשאיר בצד את נושא האקלים. פוטין השתתף בשיחת וידאו, אמר שהוא פתוח להסדר וטען שזו לא פלישה, ומנהיגי אירופה תקפו אותו; טראמפ הודיע על הפסקת אש זמנית באוקראינה בימים הקרובים. זלנסקי לא הוזמן, וגם דרום אפריקה לא. הפסגה מסתיימת בארוחה של טראמפ עם נשיא סין סי ג׳ינפינג, פגישתם הרביעית השנה, וצפויה הארכה של הפסקת האש במלחמת המכסים, שפגה ב-10 בינואר.""",
"""גלובל טיימס הסיני (שופר של המשטר) מציג את הפגישות כ“יציבות אסטרטגית” ומבליט שיתוף פעולה בבינה מלאכותית. SCMP מהונג קונג מציין שטראמפ התחמק משאלה אם סי באמת הסכים להאריך את ההסכם. אל-ג׳זירה מביאה מומחים שמדברים על “פיצול העולם”, ודה נשיונל מאבו דאבי מתארת את הביקורת על השיחה החמה של ונס ורוביו עם שר החוץ הרוסי לברוב.""",
[["The National (איחוד האמירויות)",NAT],["Al Jazeera",AJ2],["Global Times (סין)",GT],["SCMP (הונג קונג)",SCMP1]],
[im("https://www.thenationalnews.com/resizer/v2/LOA4ZWRNWQDK4MX6IFUIY7XA7I.jpg?auth=8e3bcd04d039412efaf00782c544282f12c6921abfaaff43f78aaf48e4f31773&smart=true&width=1200&height=630","AFP","The National",NAT,"טראמפ וסי לוחצים ידיים"),
 im("https://cdn.i-scmp.com/sites/default/files/styles/og_image_scmp_generic/public/d8/images/canvas/2026/12/14/c865941a-5722-4789-9a59-7490c63b6ec0_d3141708.jpg?itok=848pox0M&v=1797193941","X/@SpoxCHN_MaoNing","SCMP",SCMP1),
 im("https://www.globaltimes.cn/Portals/0/attachment/2026/2026-12-13/b91c767b-bc0e-4178-8a2e-83dfcf54b98c.jpeg","","Global Times",GT)]),
st("p5","politics",
"אחרי חודשים של נתק: האיחוד האירופי וישראל מתחילים להתקרב",
"""שר החוץ החדש יאיר לפיד קיבל שיחה מראש מדיניות החוץ של האיחוד, קאיה קאלאס, שקודמו גדעון סער ניתק איתה קשר לפני כחצי שנה, והיא צפויה לבקר בישראל השבוע. איזנקוט שוחח עם נשיאת הנציבות על הסרת הסנקציות שהוצעו נגד ישראל, ולפי השבועון היהודי-גרמני יודישה אלגמיינה כבר אין להן רוב בין 27 המדינות. לפיד גם החליט לפתוח מחדש את השגרירות בדבלין.""",
"""יודישה אלגמיינה (גרמנית) אופטימי בזהירות ומזכיר שהנזק של השנים האחרונות לא ייעלם מעצמו. i24NEWS מביא את ביקורת הליכוד על פתיחת השגרירות באירלנד ועל ההחלפות בצמרת.""",
[["Jüdische Allgemeine (גרמניה)",JA],["i24NEWS",I24]],
[im("https://cdn.i24news.tv/uploads/45/c4/c3/12/21/5b/4b/a9/2f/21/34/ae/d8/00/b9/03/45c4c312215b4ba92f2134aed800b903.png","","i24NEWS",I24,"טראמפ ואיזנקוט")]),
st("a1","ai",
"OpenAI משיקה את Skydive: ‏ChatGPT מפעיל את המק בזמן אמת",
"""OpenAI השיקה ב-14 בדצמבר את Skydive, ממשק באפליקציית ChatGPT למק שרואה את המסך ומפעיל את המחשב לפי הוראות בכתב או בקול, כשהמשתמש צופה ויכול לעצור או לתקן. לפי החברה הוא מהיר פי 10 ויותר מכלי השליטה במחשב הקודמים שלה: במבחן OSWorld 2.1 משימות לקחו כ-2 דקות במקום 11. בשלב ראשון הוא זמין למנויי Pro מחוץ לאיחוד האירופי, בריטניה ושווייץ, ולמנויי Business Premium; Windows יגיע בהמשך.""",
"""נתוני המהירות הם של OpenAI עצמה, ושני המקורות נשענים על ההודעה שלה.""",
[["OpenAI",OAI],["The Neuron",NEU]],
[im("https://images.ctfassets.net/kftzwdyauwt9/6y5aYY5EyCijGgcWMLBTyH/741474c664d176a852c575a1244b08ef/meet-skydive-open-graph.png?w=1600&h=900&fit=fill","","OpenAI",OAI,"Skydive")]),
st("a2","ai",
"גוגל משיקה סוכן Gemini שעובד ברקע ושולח תדריך בוקר",
"""בלשונית חדשה באפליקציית Gemini יש עכשיו סוכן שמנהל משימות ברקע, מתחבר לג׳ימייל, ליומן, לדרייב ולתמונות לפי מה שהמשתמש מאשר, ושולח כל בוקר תדריך עם סדרי עדיפויות והתנגשויות ביומן. צעדים רגישים כמו שליחת הודעה או קנייה דורשים אישור מפורש. בהתחלה בארה״ב, קנדה, אוסטרליה ודרום קוריאה. במקביל יצא Gemini 4 Live, מצב קול ווידאו ביותר מ-70 שפות.""",
"""The Decoder הגרמני מפרט איך המשימות רצות במחשבים וירטואליים מבודדים בענן של גוגל; The Neuron מציין שבהתחלה זה חינם למשתמשים זכאים.""",
[["The Decoder",DEC],["The Neuron",NEU]],
[im("https://the-decoder.com/wp-content/uploads/2026/12/google_gemini_agent.png","","The Decoder",DEC,"סוכן Gemini")]),
st("a3","ai",
"בריטניה מחייבת את מטא לפתוח את ווטסאפ לסוכני AI מתחרים",
"""רשות התחרות הבריטית (CMA) הורתה ב-14 בדצמבר למטא לאפשר לעוזרים ולסוכנים של חברות AI אחרות לשלוח הודעות למשתמשי ווטסאפ עם מספרים בריטיים, באותם תנאים כמו לשאר העסקים. לפי הרשות, מטא השיקה את הסוכן שלה Muse בבריטניה ב-23 בנובמבר, הבליטה אותו בווטסאפ והגבילה סוכנים מתחרים. זה צו זמני בזמן החקירה ולא קביעה שמטא הפרה את החוק, אבל הפרה שלו עלולה לעלות עד 5% מהמחזור העולמי.""",
"""מטא טוענת שאין צורך בהתערבות, כי אנשים מגיעים לעוזרי AI דרך הרבה אפליקציות ואתרים, וווטסאפ אינו ערוץ הכרחי.""",
[["TechRepublic",TR],["The Neuron",NEU]],
[im("https://assets.techrepublic.com/uploads/2026/12/mourizal-zativa-bNBl5cHclMA-unsplash.jpg?f=jpeg","Mourizal Zativa/Unsplash","TechRepublic",TR,"סמל ווטסאפ")]),
st("a4","ai",
"DeepSeek הסינית משחררת מודל פתוח שמפעיל את המחשב",
"""DeepSeek שחררה את V4.1-Flash-1214 במשקלים פתוחים ברישיון MIT: 763 מיליארד פרמטרים והקשר של מיליון טוקנים. החידוש המרכזי הוא הפעלה של כמה כלים במקביל, שמאיצה סוכנים. החברה מדווחת על קפיצה במבחני שליטה במחשב ובקוד, והמחיר נשאר נמוך מאוד: 0.15 דולר למיליון טוקנים של קלט בשעות השפל. לפי VentureBeat המודל אומן גם על שבבי Ascend של וואווי, לצד שבבי Nvidia.""",
"""התוצאות דווחו על ידי החברה. VentureBeat מציין שהמודל עדיין מאחורי המודלים הסגורים בהסקה מדעית, ושצריך כמה כרטיסים חזקים כדי להריץ אותו בבית.""",
[["VentureBeat",VB],["The Neuron",NEU]],
[im("https://images.ctfassets.net/jdtwqhzvc2n1/3nw0StFO5PwgCWrGaCTXjj/6390adaa4ff6907964c6975358c71436/Code-Sprayed_Whale_in_the_Storm.png?w=800&q=75","איור שנוצר ב-AI","VentureBeat",VB,"איור לווייתן")]),
st("t1","tech",
"אפל מביאה את Apple Intelligence לסין, עם המודל של עליבאבא",
"""עם עדכון iOS 27.3 הגיעו לראשונה תכונות Apple Intelligence לסין, אחרי אישור הרגולטור, וברקע עובד המודל Qwen של עליבאבא: תרגום חי בשיחות, כלי כתיבה, סיכומי מיילים והתראות, חיפוש בתמונות, וסירי שמעבירה שאלות מורכבות ל-Qwen. Siri AI החדשה לא כלולה. התכונות עובדות באייפון 15 Pro ואילך ובמחשבים ובאייפדים עם שבבי M.""",
"""MacRumors מפרט את כל הרשימה; The Neuron מצרף לזה גם הרחבה של Siri AI באפליקציות בארה״ב.""",
[["MacRumors",MR],["The Neuron",NEU]],
[]),
st("t2","tech",
"Kling הסינית: סרטון AI של 45 שניות בהרצה אחת",
"""קוואישו הסינית השיקה את Kling 4.5 Preview, שמייצר סרטון של 3 עד 45 שניות בהרצה אחת מטקסט או מתמונה, עם דיאלוג בכמה שפות וסנכרון שפתיים. מצב טיוטה זול ב-480p נותן לבדוק רעיון לפני הפקה ב-1080p. לפי החברה יש לה יותר מ-100 מיליון משתמשים ו-50 אלף לקוחות עסקיים.""",
"""מקור סיני אחד (TechNode) שמסתמך על החברה, ו-The Neuron שמסכם אותו.""",
[["TechNode",TN],["The Neuron",NEU]],
[]),
st("s1","stories",
"חמישה אחים בנו 430 מדרגות על צוק כדי שאמם בת ה-86 תחזור הביתה",
"""בכפר ינאן שבמחוז ג׳ג׳יאנג בסין רצתה אם בת 86 לחזור לביתה בהרים ולא לגור בעיר. חמשת ילדיה יצקו בעצמם, בזמנם הפנוי ובמשך יותר מחודשיים, שביל של 430 מדרגות ו-11 פניות, ורחפן משא שכור העלה את החומרים לצוק. הם מימנו הכול בעצמם, והאם הוסיפה 50 אלף יואן. ברשת קראו לו “סולם כיבוד ההורים”.""",
"""אתר החדשות הסיני Tide News מביא את הפרטים המלאים; SCMP מהונג קונג מביא ציטוט מהמשפחה: “כשהיינו קטנים היא החזיקה לנו את היד בירידה מההר, עכשיו תורנו להחזיר אותה הביתה”. הסיפור פורסם באמצע נובמבר והמשיך להתגלגל ברשת.""",
[["Tide News (סין)",TIDE],["SCMP",SCMP2]],
[im("https://meizi-chao-pub.8531.cn/2118541106604789768_1280px.jpg?width=1280&height=958","","Tide News",TIDE,"המדרגות על הצוק"),
 im("https://cdn.i-scmp.com/sites/default/files/styles/og_image_scmp_generic/public/d8/images/canvas/2026/11/16/9eced787-d0d1-418c-af3e-9b5f3abb9ab6_7cdfb529.jpg?itok=v11J4mbp&v=1794822400","QQ.com","SCMP",SCMP2)]),
st("s2","stories",
"27 אלף סחלבים קיבלו בית חדש לפני שכרתו את העצים שלהם",
"""כשהרחבת כביש בקוז׳יקוד שבמדינת קרלה בהודו איימה על עצים שעליהם גדלו סחלבים, חוקרים העבירו 27,324 סחלבים מ-21 מינים לשלושה אתרים חדשים. אחרי שנה עד שנתיים שרדו 19,511 (71%), וכרבע מהם כבר פרחו. בפארק מוגן שרדו כמעט 88%, ובחוף פתוח לרסס מלח רק 29%.""",
"""מקור אחד שקראתי (Devdiscourse, על מחקר שפורסם בכתב העת Plants). החוקרים מזהירים ששנתיים של מעקב הן מעט מדי.""",
[["Devdiscourse (הודו)",DD]],
[im("https://www.devdiscourse.com/img?imageUrl=https://devdiscourse.blob.core.windows.net/devnews/15_10_2026_15_31_15_417353.png&width=920&format=jpeg","","Devdiscourse",DD,"סחלבים")]),
st("c1","people",
"בגיל 21: ג׳אבוחיר סינדרוב מאוזבקיסטן הוא אלוף העולם בשחמט",
"""סינדרוב גבר על אלוף העולם ההודי גוקש דומארג׳ו 7.5–5.5 באליפות העולם בז׳נבה, והבטיח את התואר בתיקו במשחק ה-13, משחק אחד לפני הסוף. את המשחק ה-12 הוא ניצח ביום הולדתו ה-21. הוא אלוף העולם ה-19 בשחמט, וזכה ב-1.45 מיליון דולר.""",
"""מקור אחד שקראתי (Chess.com, שמארגן ומסקר את האליפות יחד עם FIDE).""",
[["Chess.com",CC]],
[im("https://images.chesscomfiles.com/uploads/v1/news/2303299.e3a30fab.5000x5000o.76a4ae2a336d.png","Michal Walusza/FIDE","Chess.com",CC,"סינדרוב")]),
st("c2","people",
"מגזין טיים בחר במנכ״ל Anthropic, דריו אמודיי, לאיש השנה",
"""טיים הכריז ב-10 בדצמבר על דריו אמודיי, מייסד ומנכ״ל Anthropic, כאיש השנה 2026. לפי המגזין, מודלי Claude של החברה הפכו למרכזיים בשימוש בבינה מלאכותית בחינוך, בעסקים, במדע ובביטחון. טיים מתאר אותו כמדען שבונה מערכות חזקות ובו בזמן מזהיר מהסכנות שלהן, ומביא דעות שנעות בין “מציל המין האנושי” ל“האיש המסוכן בעולם”.""",
"""גילוי נאות: Claude, שכותב את העמוד הזה, הוא מוצר של Anthropic. מקור אחד שקראתי (רשת התחנות של Cox Media).""",
[["WPXI / Cox Media",WPXI]],
[im("https://cmg-cmg-tv-10080-prod.cdn.arcpublishing.com/resizer/v2/https%3A%2F%2Fcloudfront-us-east-1.images.arcpublishing.com%2Fcmg%2FJPS5T5ZU7VGZNMDVCQPQVKJZNQ.jpg?auth=6ec11835704505c1396393152549ad3137196b8639778f443150b5f96598b560&width=1200&height=630&smart=true","Finn Gomez/Getty Images","WPXI",WPXI,"דריו אמודיי")]),
st("d1","different",
"מתחת לים מול חוף הכרמל: שרידי יישוב מתקופת הברונזה",
"""חוקרים מאוניברסיטת חיפה ומאוניברסיטת קליפורניה בסן דייגו סקרו בין 2017 ל-2025 את מפרץ נווה ים, ליד תל נאמי, ומצאו מתחת למים שרידי בתים לאורך כ-50 מטר, חלקם רק 40 ס״מ מתחת לקרקעית, שלושה קברים בנויים אבן ועשרה עוגנים. תל נאמי היה מרכז מסחר לפני כ-4,000 שנה, ונחושת שנמצאה במפרץ נקשרה בעבר למכרות בערבה. מפלס הים עלה מאז לפחות בשני מטרים. המחקר פורסם בכתב העת Antiquity.""",
"""מקור אחד שקראתי (Greek Reporter, על פי המאמר המדעי).""",
[["Greek Reporter",GR]],
[im("https://greekreporter.com/wp-content/uploads/2026/12/a-diver-examines-an-ancient-stone-anchor-on-the-seabed-near-the-bronze-age-settlement-of-tel-nami-off-israels-mediterranean-coast-credit-marko-runjajic-ccby4.png","Marko Runjajić, CC BY 4.0","Greek Reporter",GR,"צוללן ליד עוגן אבן עתיק")]),
]
THEME={"title":"חורף בהרים","hebdate":"ו׳ בטבת תשפ״ז","extra":"שבוע פרשת ויגש",
 "tagline":"יום קריר ומעונן חלקית, ובערב ממטרים. הנה מה שקרה בעולם.",
 "palette":["#10162f","#2b4c7e","#3a8f93","#f2b05e"],"ink":"#ffffff","accent":"#f2b05e","glass":"rgba(10,16,38,.58)",
 "display":"Secular One","motif":["clouds","rain"]}
YR="https://www.yr.no/en/forecast/hourly-table/2-281184?i=1"
WEATHER={"place":"בית מאיר","lat":31.796,"lon":35.039,"hi":12,"lo":4,"icon":"rain","short":"ממטרים בערב",
 "summary":"מעונן חלקית ויבש רוב היום. ממטרים בין 20:00 ל-22:00.",
 "src":"yr.no (אזור ירושלים)","src_url":YR,"asof":"נכון לליל שלישי",
 "hours":[[7,5,"part"],[9,10,"part"],[11,11,"part"],[13,11,"part"],[15,10,"part"],[17,8,"part"],[19,7,"moon"],[20,6,"rain"],[21,6,"rain"],[22,6,"rain"],[23,6,"cloud"]]}
ed={"edition":"2026-12-16","header":"מהדורת יום רביעי, 16 בדצמבר 2026 · נכון לליל שלישי","theme":THEME,"weather":WEATHER,"stories":S}
ids=[x["id"] for x in S]; assert len(ids)==len(set(ids))
json.dump(ed,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(S),"stories")
