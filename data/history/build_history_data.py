"""Builds history_data.json for The Curiosity Lab, Experiment 001 / History.

Every event carries:
  status: 'doc' documented in primary sources and accepted by modern scholarship
          'int' a modern interpretation (reasonable, but argued, not recorded)
          'dis' disputed: specialists actively disagree about the claim itself
          'unc' uncertain: date, place or figure is approximate
  src:    keys into SOURCES
Coordinates are modern lon/lat of the city or site; places marked approx=True are
approximate (e.g. sites whose exact location is debated).
Links between events are ALWAYS interpretations: they are our hypotheses of influence,
shown so the student can test them, not established facts.
"""
import json, os

SOURCES = {
 "SH":   "de Rachewiltz, I. (trans., 2004). The Secret History of the Mongols. Brill.",
 "JUV":  "Juvaini, ʿAta-Malik (c.1260). History of the World-Conqueror, trans. J. A. Boyle (1958). Manchester UP.",
 "RAS":  "Rashid al-Din (c.1307). Jamiʿ al-tawarikh, trans. W. M. Thackston (1998–99). Harvard.",
 "RUB":  "William of Rubruck (1255). The Mission of Friar William of Rubruck, trans. P. Jackson & D. Morgan (1990). Hakluyt Society.",
 "ZDG":  "Zhou Daguan (c.1297). A Record of Cambodia: The Land and Its People, trans. P. Harris (2007). Silkworm Books.",
 "CHC6": "Franke, H. & Twitchett, D. (eds., 1994). The Cambridge History of China, Vol. 6: Alien Regimes and Border States, 907–1368. CUP.",
 "CHME": "Biran, M. & Kim, H. (eds., 2023). The Cambridge History of the Mongol Empire. CUP.",
 "ALL":  "Allsen, T. (2001). Culture and Conquest in Mongol Eurasia. CUP.",
 "ABU":  "Abu-Lughod, J. (1989). Before European Hegemony: The World System A.D. 1250–1350. OUP.",
 "JAC":  "Jackson, P. (2017). The Mongols and the Islamic World. Yale UP.",
 "JACD": "Jackson, P. (1999). The Delhi Sultanate: A Political and Military History. CUP.",
 "MAY":  "May, T. (2012). The Mongol Conquests in World History. Reaktion.",
 "MOR":  "Morgan, D. (2007). The Mongols, 2nd ed. Blackwell.",
 "MORY": "Morgan, D. (1986). 'The “Great Yasa of Chingiz Khan” and Mongol law in the Ilkhanate.' BSOAS 49(1), 163–176.",
 "ROS":  "Rossabi, M. (1988). Khubilai Khan: His Life and Times. University of California Press.",
 "ATW":  "Atwood, C. (2004). Encyclopedia of Mongolia and the Mongol Empire. Facts on File.",
 "CON":  "Conlan, T. (2001). In Little Need of Divine Intervention: Takezaki Suenaga's Scrolls of the Mongol Invasions of Japan. Cornell.",
 "WOOD": "Wood, F. (1995). Did Marco Polo Go to China? Secker & Warburg.",
 "VOG":  "Vogel, H. U. (2013). Marco Polo Was in China: New Evidence from Currencies, Salts and Revenues. Brill.",
 "VIC":  "Vickery, M. (1995). 'Piltdown 3: further discussion of the Ram Khamhaeng inscription.' Journal of the Siam Society 83.",
 "AUN":  "Aung-Thwin, M. (1998). Myth and History in the Historiography of Early Burma. Ohio University Press.",
 "TAY":  "Taylor, K. W. (2013). A History of the Vietnamese. CUP.",
 "RIC":  "Ricklefs, M. C. (2008). A History of Modern Indonesia since c.1200, 4th ed. Palgrave.",
 "BUN":  "Büntgen, U. & Di Cosmo, N. (2016). 'Climatic and environmental aspects of the Mongol withdrawal from Hungary in 1242 CE.' Scientific Reports 6, 25606.",
 "PED":  "Pederson, N. et al. (2014). 'Pluvials, droughts, the Mongol Empire, and modern Mongolia.' PNAS 111(12), 4375–4379.",
 "SAY":  "Sayılı, A. (1960). The Observatory in Islam. Turkish Historical Society.",
 "UNE":  "UNESCO Memory of the World (2007). Printing woodblocks of the Tripitaka Koreana and miscellaneous Buddhist scriptures.",
 "POP":  "Census figures as tabulated in 'Population history of China', Wikipedia (rev. 1390395762, accessed 9 Dec 2026), from dynastic histories (Yuanshi etc.). Modern estimates vary widely.",
 "HO":   "Ho, Ping-ti (1970). 'An estimate of the total population of Sung-Chin China.' Études Song 1, 33–53.",
 "LANE": "Lane, G. (2006). Daily Life in the Mongol Empire. Greenwood.",
}

CATS = {"pol": "Power & politics", "war": "Conquest & conflict", "trade": "Trade & economy",
        "know": "Knowledge & technology", "rel": "Religion & culture", "pop": "People & movement"}

# id, year (start), year_end or None, title, cat, status, lon, lat, place, text, sources, extra
E = []
def ev(id, y, title, cat, status, lon, lat, place, text, src, y2=None, approx=False, note=None):
    E.append(dict(id=id, y=y, y2=y2, t=title, c=cat, s=status, lon=lon, lat=lat, pl=place,
                  tx=text, src=src, approx=approx, note=note))

ev("chinggis", 1206, "Temüjin proclaimed Chinggis Khan", "pol", "doc", 108.8, 48.5, "Onon River (Mongolia)",
   "An assembly (quriltai) of the steppe peoples proclaims Temüjin ruler as Chinggis Khan. He reorganises his followers into decimal military units that cut across old tribal loyalties.",
   ["SH", "ATW", "MAY"], approx=True, note="The exact spot on the Onon is not known.")
ev("delhi", 1206, "Delhi Sultanate founded", "pol", "doc", 77.2, 28.6, "Delhi",
   "After the murder of Muhammad of Ghor, his Turkic commander Qutb al-Din Aybak takes power in northern India. This begins the Delhi Sultanate, which over the century becomes a refuge for people fleeing the Mongols.",
   ["JACD"])
ev("pluvial", 1211, "Unusually wet years on the steppe", "pop", "int", 103.0, 47.5, "Central Mongolia",
   "Tree rings from Mongolian pines suggest that 1211–1225 was the wettest run of years in over a millennium. More grass means more horses. Researchers propose this helped fuel Mongol expansion, but it's a correlation from climate data, not a recorded cause.",
   ["PED"], y2=1225, approx=True)
ev("xixia", 1209, "Western Xia submits", "war", "doc", 106.3, 38.5, "Zhongxing (Yinchuan)",
   "The Tangut state of Western Xia submits after a Mongol siege of its capital and promises tribute and troops. It is the first settled kingdom to bow to Chinggis.",
   ["CHC6", "MAY"], y2=1210)
ev("uyghur", 1209, "Uyghurs join voluntarily", "rel", "doc", 89.2, 42.9, "Qocho (Turfan)",
   "The Uyghur ruler of Qocho submits without a fight. Uyghur scribes and administrators become central to Mongol government, and the Mongols adopt the Uyghur script to write their own language.",
   ["ALL", "ATW"], note="When the script was adopted is uncertain. Tradition links it to a captured Uyghur scribe around 1204.")
ev("jin", 1211, "War on the Jin dynasty begins", "war", "doc", 116.4, 39.9, "North China",
   "Mongol armies invade the Jurchen Jin empire, which rules northern China and its tens of millions of farmers, administrators and engineers.",
   ["CHC6", "MAY"])
ev("zhongdu", 1215, "Zhongdu (Beijing) falls", "war", "doc", 116.4, 39.9, "Zhongdu (Beijing)",
   "The Jin court has already moved south to Kaifeng (1214). The Mongols take and sack Zhongdu, the former Jin capital.",
   ["CHC6"])
ev("otrar", 1218, "The Otrar incident", "trade", "doc", 68.3, 42.85, "Otrar",
   "A caravan of Muslim merchants travelling under Mongol protection is massacred by the Khwarazmian governor of Otrar, who accuses them of spying. Chinggis's envoys demanding justice are killed or humiliated.",
   ["JUV", "JAC"])
ev("khwarazm", 1219, "Conquest of Khwarazm", "war", "doc", 66.97, 39.65, "Bukhara, Samarkand, Urgench, Merv, Nishapur",
   "A huge Mongol campaign destroys the Khwarazmian empire. Bukhara and Samarkand fall in 1220, and Urgench, Merv and Nishapur in 1221. Craftsmen are spared and deported east, while many other inhabitants are killed.",
   ["JUV", "JAC", "MAY"], y2=1221)
ev("tolls", 1221, "How many died in Khorasan?", "pop", "dis", 62.19, 37.66, "Merv / Nishapur",
   "Persian chroniclers give death tolls in the hundreds of thousands or millions for single cities like Merv. Modern historians agree the destruction was severe, but many treat such figures as rhetorical exaggerations, beyond what the cities could have held.",
   ["JUV", "JAC", "MOR"])
ev("indus", 1221, "Battle of the Indus", "war", "doc", 71.9, 33.3, "Indus River",
   "Jalal al-Din, heir of Khwarazm, escapes Chinggis by swimming his horse across the Indus. Sultan Iltutmish of Delhi declines to shelter him, probably to avoid provoking the Mongols.",
   ["JUV", "JACD"], approx=True, note="The exact battle site is debated.")
ev("rumi", 1220, "Scholars flee west and south", "pop", "unc", 32.5, 37.87, "Balkh → Konya; Khorasan → Delhi",
   "Families of scholars, mystics and officials leave Central Asia ahead of the armies. Among them is the family of the poet Jalal al-Din Rumi, who move from the Balkh region and eventually settle in Konya (Anatolia). Persian-speaking refugees also enrich the court culture of Delhi.",
   ["JACD", "JAC"], y2=1230, note="Departure dates for individual families are uncertain.")
ev("kalka", 1223, "Kalka River: first clash with the Rus'", "war", "doc", 37.6, 47.5, "Kalka River",
   "A Mongol reconnaissance force under Jebe and Sübe'etei defeats a coalition of Rus' princes and Cuman (Qipchaq) nomads, then withdraws east.",
   ["MAY", "MOR"], approx=True)
ev("death", 1227, "Death of Chinggis; Western Xia destroyed", "pol", "unc", 105.5, 36.0, "Western Xia",
   "Chinggis Khan dies during a final campaign against Western Xia, which is annihilated. Sources disagree about how he died (illness, a fall from a horse, or other stories), and his burial place has never been found.",
   ["SH", "RAS", "ATW"], approx=True)
ev("yasa", 1225, "Was there a written 'Great Yasa'?", "pol", "dis", 102.8, 47.2, "Mongol court",
   "Later writers describe a written law code, the Great Yasa, issued by Chinggis Khan. David Morgan and others argue that no single code ever existed. Instead there was a growing body of decrees and customs, and later writers presented it as a fixed code.",
   ["MORY", "JUV"], approx=True)
ev("ogodei", 1229, "Ögödei elected Great Khan", "pol", "doc", 102.8, 47.2, "Mongolia",
   "Chinggis's third son becomes Great Khan. The empire shifts from raiding to governing: taxation, census-taking and a capital.",
   ["SH", "JUV", "CHME"])
ev("goryeo", 1231, "Mongol invasions of Goryeo (Korea)", "war", "doc", 126.5, 37.7, "Ganghwa Island",
   "Mongol armies invade Korea repeatedly. In 1232 the Goryeo court withdraws to Ganghwa Island, which can't be reached by cavalry, and holds out for nearly three decades while the mainland suffers.",
   ["CHME", "ATW"], y2=1259)
ev("tripitaka", 1237, "The Tripitaka Koreana is carved", "rel", "doc", 126.45, 37.62, "Ganghwa (now kept at Haeinsa)",
   "The Goryeo court has the entire Buddhist canon carved onto more than 80,000 woodblocks, partly as an appeal for protection against the invaders. The earlier set had been burned in 1232. The blocks survive today.",
   ["UNE"], y2=1248)
ev("jinfall", 1234, "Jin dynasty falls", "war", "doc", 114.6, 33.0, "Caizhou",
   "The last Jin emperor dies at Caizhou, besieged by Mongol and Southern Song forces fighting as allies. The alliance soon collapses into a Song–Mongol war that lasts 45 years.",
   ["CHC6"])
ev("yam", 1234, "The yam relay network", "trade", "doc", 102.8, 47.2, "Empire-wide",
   "Under Ögödei, relay stations with fresh horses are set up across the empire for envoys, officials and licensed merchants. Travellers carry a paiza, a metal tablet of authority.",
   ["ALL", "LANE", "JUV"], approx=True, note="Dates and coverage grew over decades.")
ev("karakorum", 1235, "Karakorum becomes a walled capital", "pol", "doc", 102.8, 47.2, "Karakorum",
   "Ögödei builds walls and a palace at Karakorum. It becomes a meeting point for envoys, merchants, captive artisans and clergy from across Eurasia.",
   ["RUB", "CHME"])
ev("west", 1236, "Western campaign: Volga to Hungary", "war", "doc", 30.5, 50.45, "Rus', Poland, Hungary",
   "Batu and Sübe'etei conquer the Volga Bulghars and the Rus' principalities. Kyiv falls in 1240, and in 1241 Mongol armies win at Legnica and Mohi in central Europe.",
   ["MAY", "MOR", "CHME"], y2=1241)
ev("withdraw", 1242, "Why did the Mongols leave Hungary?", "war", "dis", 19.0, 47.5, "Hungary",
   "Mongol armies suddenly withdraw east in 1242. The traditional explanation is the news of Ögödei's death (December 1241) and the coming succession politics. Other researchers point to wet weather that turned the Hungarian plain into marsh and reduced pasture (tree-ring evidence), or to supply problems.",
   ["BUN", "MOR", "JAC"])
ev("kosedag", 1243, "Köse Dağ: Seljuk Anatolia becomes a vassal", "war", "doc", 38.7, 40.0, "Köse Dağ (Anatolia)",
   "The Seljuk Sultanate of Rum is defeated and becomes a tributary of the Mongols.",
   ["JAC"], approx=True)
ev("sakya", 1247, "Sakya Pandita meets Köten", "rel", "doc", 102.64, 37.93, "Liangzhou (Wuwei)",
   "The Tibetan Buddhist master Sakya Pandita meets the Mongol prince Köten. This begins a lasting relationship between Tibetan Buddhist leaders and the Mongol rulers.",
   ["CHME", "ATW"])
ev("mamluk", 1250, "Mamluks seize power in Egypt", "pol", "doc", 31.24, 30.04, "Cairo",
   "Slave soldiers (mamluks), many of them Qipchaq Turks bought from the steppe, overthrow the Ayyubid dynasty. Many of these soldiers ended up in the slave markets because of steppe wars, including Mongol ones.",
   ["JAC"])
ev("mongke", 1251, "Möngke becomes Great Khan", "pol", "doc", 102.8, 47.2, "Karakorum",
   "The family of Tolui takes power. Möngke launches two great campaigns at once: Hülegü to the west, and Möngke and Kublai against Song China.",
   ["JUV", "CHME"])
ev("dali", 1253, "Kingdom of Dali conquered", "war", "doc", 100.2, 25.6, "Dali (Yunnan)",
   "Kublai conquers the Dali kingdom in Yunnan, outflanking the Song and opening routes towards Southeast Asia.",
   ["ROS", "CHC6"], y2=1254)
ev("rubruck", 1254, "Rubruck's debate at Karakorum", "rel", "doc", 102.8, 47.2, "Karakorum",
   "The Franciscan friar William of Rubruck reaches Möngke's court. He describes a formal debate between Christian, Muslim and Buddhist spokesmen, and a city where people of many faiths lived side by side.",
   ["RUB"], y2=1255)
ev("alamut", 1256, "Alamut surrenders to Hülegü", "war", "doc", 50.59, 36.44, "Alamut",
   "The fortress-state of the Nizari Ismailis surrenders. Its famous library is partly destroyed. The scholar Nasir al-Din al-Tusi, who had lived among the Ismailis, enters Hülegü's service.",
   ["JUV", "JAC"])
ev("baghdad", 1258, "Sack of Baghdad", "war", "doc", 44.4, 33.3, "Baghdad",
   "Hülegü's army takes Baghdad and kills the last Abbasid caliph, al-Mustaʿsim. The Abbasid caliphate in Baghdad, a symbolic centre of the Muslim world, ends.",
   ["JAC", "RAS"], note="The number of dead is disputed. Sources give figures from tens of thousands to 800,000 or more.")
ev("maragheh", 1259, "Maragheh observatory founded", "know", "doc", 46.24, 37.39, "Maragheh",
   "With Hülegü's support, al-Tusi founds an observatory and library at Maragheh. Astronomers come from as far as China, and its star tables and planetary models are later studied far beyond Iran.",
   ["SAY", "ALL"])
ev("mongkedeath", 1259, "Möngke dies at Diaoyu fortress", "pol", "unc", 106.27, 30.0, "Diaoyucheng (Sichuan)",
   "Möngke dies while besieging a Song mountain fortress in Sichuan. Sources disagree on the cause (dysentery, cholera or a wound). His death triggers a succession struggle across the whole empire.",
   ["CHC6", "ROS"])
ev("goryeopeace", 1259, "Goryeo makes peace", "pol", "doc", 126.97, 37.97, "Kaegyong",
   "Goryeo submits. Its crown prince travels to the Mongol court, and the dynasty becomes a junior partner linked by royal marriages.",
   ["CHME"])
ev("aynjalut", 1260, "Ayn Jalut", "war", "doc", 35.36, 32.55, "Ayn Jalut (Galilee)",
   "Mamluk Egypt defeats a Mongol army in Palestine. Hülegü had withdrawn most of his forces east after Möngke's death.",
   ["JAC", "MAY"])
ev("kublai", 1260, "Kublai vs Ariq Böke: civil war", "pol", "doc", 116.2, 42.36, "Kaiping / Shangdu",
   "Two brothers each claim to be Great Khan. Kublai, with the resources of North China behind him, wins by 1264. The empire never again acts as one, and it splits into four realms: the Yuan, the Ilkhanate, the Golden Horde and the Chagatai Khanate.",
   ["ROS", "CHME"], y2=1264)
ev("paper", 1260, "Zhongtong paper money", "trade", "doc", 116.4, 39.9, "North China",
   "Kublai issues a new paper currency backed by silver and silk reserves, building on Song and Jin practice. Later in the century overprinting causes inflation.",
   ["ROS", "CHC6"])
ev("berke", 1262, "Golden Horde vs Ilkhanate", "pol", "doc", 47.5, 47.0, "Caucasus",
   "Berke, khan of the Golden Horde and a convert to Islam, goes to war with his cousin Hülegü and allies with Mamluk Egypt. Mongols fight Mongols, and a Mongol khanate allies with a Muslim power against other Mongols.",
   ["JAC", "MAY"], approx=True)
ev("phagspa", 1269, "The 'Phags-pa script", "know", "doc", 116.4, 39.9, "Kublai's court",
   "Kublai orders the Tibetan lama 'Phags-pa to design a new alphabet that can write all the languages of the empire. It's used officially on seals, coins and paiza, but never replaces existing scripts.",
   ["ROS", "CHC6"])
ev("dadu", 1267, "Building Dadu (Khanbaliq)", "pol", "doc", 116.4, 39.9, "Dadu (Beijing)",
   "Construction of a new capital begins next to the ruins of Zhongdu. The political centre of the empire moves from Mongolia into China.",
   ["ROS", "CHC6"])
ev("xiangyang", 1268, "Siege of Xiangyang and Persian trebuchets", "know", "doc", 112.14, 32.04, "Xiangyang",
   "The twin Song fortress cities resist for five years. In 1273 engineers sent from the Ilkhanate, named in the Yuanshi as Ismaʿil and ʿAla al-Din, build counterweight trebuchets that break the defences. Military technology travels 6,000 km.",
   ["ROS", "CHC6", "ALL"], y2=1273)
ev("yuan", 1271, "Kublai proclaims the Yuan dynasty", "pol", "doc", 116.4, 39.9, "Dadu",
   "Kublai adopts a Chinese dynastic name, Da Yuan, presenting himself as a legitimate emperor of China as well as Great Khan.",
   ["ROS"])
ev("polo", 1271, "Marco Polo's journey", "trade", "dis", 118.6, 24.9, "Venice → Dadu → Quanzhou",
   "According to his book, the Venetian Marco Polo travels to Kublai's court and serves him until about 1292. Frances Wood (1995) questioned whether he ever reached China, noting things he leaves out such as tea and the Great Wall. Hans Ulrich Vogel (2013) argues his precise details of paper money, salt production and revenues could only come from first-hand knowledge.",
   ["WOOD", "VOG"], y2=1295)
ev("japan", 1274, "Invasions of Japan", "war", "dis", 130.4, 33.6, "Hakata Bay",
   "Yuan and Korean fleets attack Japan in 1274 and 1281. The 1281 fleet is wrecked by a typhoon. Whether a storm decided the shorter 1274 campaign is disputed. Thomas Conlan, using the scroll of the warrior Takezaki Suenaga, argues Japanese resistance mattered more than the later legend of 'divine winds' (kamikaze) suggests.",
   ["CON", "ROS"], y2=1281)
ev("linan", 1276, "Lin'an (Hangzhou) surrenders", "war", "doc", 120.17, 30.25, "Lin'an (Hangzhou)",
   "The Song capital, perhaps the largest city in the world at the time, surrenders largely intact. The Yuan inherits the commercial economy of South China.",
   ["CHC6", "ROS"])
ev("yamen", 1279, "Battle of Yamen: the end of the Song", "war", "doc", 113.1, 22.2, "Yamen",
   "The last Song loyalist fleet is destroyed off the Guangdong coast. For the first time, all of China is ruled by a conquest dynasty from the steppe.",
   ["CHC6"], approx=True)
ev("quanzhou", 1280, "Quanzhou: a hub of maritime trade", "trade", "doc", 118.6, 24.9, "Quanzhou (Zaitun)",
   "Under the Yuan, the port of Quanzhou (Zaitun) flourishes as a hub linking China with Southeast Asia, India and the Persian Gulf. Muslim, Hindu and Christian merchants leave gravestones and temples there.",
   ["ABU", "CHME"], y2=1300, approx=True)
ev("pagan", 1277, "Yuan and Pagan (Burma)", "war", "dis", 94.86, 21.17, "Ngasaunggyan → Pagan",
   "Yuan forces defeat Pagan's army in 1277, and a Yuan expedition in 1287 is followed by the fragmentation of the Pagan kingdom. Older histories say the Mongols sacked Pagan. Michael Aung-Thwin argues this is a myth: the kingdom was already weakening from inside, and there's little evidence the Mongols ever reached the capital.",
   ["AUN", "CHME"], y2=1287)
ev("daiviet", 1285, "Dai Viet repels the Yuan", "war", "doc", 106.7, 20.9, "Bạch Đằng River",
   "Dai Viet, led by Trần Hưng Đạo, defeats Yuan invasions in 1285 and 1287–88. At the Bạch Đằng River the Yuan fleet is trapped on stakes hidden by the tide. Dai Viet nevertheless sends tribute to keep the peace.",
   ["TAY"], y2=1288)
ev("census", 1290, "The Yuan census: 58.8 million people", "pop", "dis", 116.4, 39.9, "Yuan China",
   "The Yuan registers 13.2 million households and 58.8 million people. Around 1200, the Song and Jin registers together had counted about 76 million. Was this a real population collapse from war, famine and flight, or did the Yuan simply fail to count many people? Historians disagree.",
   ["POP", "HO", "CHC6"])
ev("sauma", 1287, "Rabban Sauma travels to Europe", "rel", "doc", 46.29, 38.08, "Tabriz/Maragheh → Rome, Paris, Bordeaux",
   "A Turkic Christian monk born near Dadu is sent by the Ilkhan Arghun to European kings and the Pope to propose an alliance against the Mamluks. He meets Philip IV of France and Edward I of England. The reverse journey of Marco Polo.",
   ["RAS", "CHME", "MAY"], y2=1288)
ev("ramkhamhaeng", 1292, "The Ram Khamhaeng inscription", "rel", "dis", 99.8, 17.0, "Sukhothai",
   "A stone inscription dated 1292 describes King Ram Khamhaeng of Sukhothai and the invention of Thai script. Today it is a national treasure. Michael Vickery and others argued that it was composed centuries later. Physical tests in 1990 suggested an age similar to other Sukhothai inscriptions. The debate is not fully settled.",
   ["VIC"])
ev("java", 1292, "Yuan expedition to Java; Majapahit founded", "war", "doc", 112.38, -7.56, "East Java (Trowulan)",
   "A Yuan fleet arrives to punish the Javanese king Kertanagara, who had insulted Yuan envoys, but he is already dead. The prince Raden Wijaya uses the Yuan army to defeat his rival, then turns on it and drives it out. In 1293 he founds Majapahit, which becomes a great maritime power.",
   ["RIC", "CHME"], y2=1293)
ev("kublaideath", 1294, "Kublai dies; a Catholic mission in Dadu", "rel", "doc", 116.4, 39.9, "Dadu",
   "Kublai dies in 1294. The same year, the Franciscan John of Montecorvino arrives in Dadu. He later becomes the city's first Catholic archbishop.",
   ["ROS", "CHME"])
ev("ghazan", 1295, "Ghazan converts to Islam", "rel", "doc", 46.29, 38.08, "Tabriz",
   "Ghazan, the new Ilkhan, converts to Islam, and the Ilkhanate becomes a Muslim state. His minister Rashid al-Din later writes one of the first 'world histories', covering China, India, the Turks, the Franks and the Mongols.",
   ["RAS", "JAC"])
ev("angkor", 1296, "Zhou Daguan visits Angkor", "trade", "doc", 103.87, 13.41, "Angkor",
   "A Yuan envoy spends a year at the Khmer capital. His record is the only surviving eyewitness description of daily life at Angkor: markets, Chinese traders, and religious life.",
   ["ZDG"], y2=1297)
ev("kili", 1299, "Delhi stops the Mongols at Kili", "war", "doc", 77.1, 28.75, "Kili, near Delhi",
   "The Chagatai Mongols invade India several times. Sultan ʿAlaʾ al-Din Khalji's army blocks them outside Delhi in 1299 and in later campaigns. India becomes one of the few regions to hold off Mongol conquest.",
   ["JACD"], approx=True)

LINKS = [
 # from, to, label (always an interpretation)
 ("pluvial", "chinggis", "More pasture may have supported more horses and warriors"),
 ("chinggis", "xixia", "First test of steppe armies against walled cities"),
 ("uyghur", "ogodei", "Uyghur scribes and administrators staffed Mongol government"),
 ("xixia", "jin", "Western Xia submission secured the flank before invading Jin"),
 ("jin", "zhongdu", "Direct consequence"),
 ("otrar", "khwarazm", "The massacre gave the reason (or pretext) for war"),
 ("khwarazm", "tolls", "The conquest is the source of the disputed death tolls"),
 ("khwarazm", "indus", "The fleeing Khwarazmian heir was pursued to the Indus"),
 ("khwarazm", "rumi", "Refugees fled the destruction of Khorasan"),
 ("indus", "delhi", "Delhi avoided war by refusing to help Jalal al-Din"),
 ("rumi", "delhi", "Persian scholars and officials strengthened Delhi's court"),
 ("khwarazm", "kalka", "Pursuit across the Caspian led the army to the Rus' steppe"),
 ("ogodei", "yam", "Governing a huge empire needed fast communication"),
 ("ogodei", "karakorum", "Moving from campaign camp to imperial capital"),
 ("yam", "rubruck", "Envoys like Rubruck crossed Eurasia on the relay system"),
 ("goryeo", "tripitaka", "Re-carving the canon as an appeal for protection"),
 ("jinfall", "linan", "Song and Mongol allies became enemies after 1234"),
 ("ogodei", "withdraw", "Ögödei's death is the traditional explanation"),
 ("west", "withdraw", "The campaign that ended in withdrawal"),
 ("west", "mamluk", "Steppe wars filled the slave markets that supplied mamluk soldiers"),
 ("mongke", "alamut", "Hülegü's western campaign"),
 ("alamut", "maragheh", "Al-Tusi moved from Ismaili service to Hülegü's"),
 ("alamut", "baghdad", "The same campaign continued to Baghdad"),
 ("mongke", "dali", "Outflanking the Song from the southwest"),
 ("mongkedeath", "aynjalut", "Hülegü withdrew most troops after Möngke died"),
 ("mongkedeath", "kublai", "No agreed successor led to civil war"),
 ("kublai", "berke", "The empire splits into rival khanates"),
 ("baghdad", "berke", "Berke, a Muslim, was outraged by the killing of the caliph"),
 ("mamluk", "aynjalut", "The Mamluk army that stopped the Mongols"),
 ("berke", "aynjalut", "The Golden Horde and the Mamluks became allies against the Ilkhanate"),
 ("sakya", "phagspa", "'Phags-pa was Sakya Pandita's nephew"),
 ("kublai", "dadu", "Kublai's power base was China, not Mongolia"),
 ("kublai", "paper", "Paying for government and war"),
 ("maragheh", "xiangyang", "Ilkhanate–Yuan exchange of experts and techniques"),
 ("xiangyang", "linan", "Breaking Xiangyang opened the Yangzi route to Lin'an"),
 ("goryeopeace", "japan", "Korean ships and sailors were drafted for the invasions"),
 ("linan", "yamen", "Loyalists fled south with the last Song princes"),
 ("yamen", "quanzhou", "The southern ports passed to the Yuan"),
 ("dali", "pagan", "Yunnan became the base for campaigns into Burma"),
 ("quanzhou", "java", "The fleet sailed from the Fujian coast"),
 ("quanzhou", "angkor", "Chinese merchants were already active at Angkor"),
 ("linan", "census", "Conquest of the south: how many survived, and how many were counted?"),
 ("jinfall", "census", "Decades of war in the north"),
 ("polo", "paper", "Marco Polo's description of paper money is key evidence in the debate"),
 ("sauma", "polo", "Travellers going in opposite directions"),
 ("ghazan", "sauma", "Ilkhans sought Christian allies until Islam became the state religion"),
 ("berke", "ghazan", "Islam spreads among Mongol ruling families"),
 ("rubruck", "kublaideath", "Christian missions to the Mongol court"),
 ("kublai", "kili", "Rival khanates (here Chagatai) pursued their own wars of expansion"),
]

POWERS = {
 1200: [("Jin (Jurchen)", 113, 40), ("Southern Song", 116, 28), ("Western Xia (Tangut)", 104, 38.5), ("Qara Khitai", 76, 43),
        ("Khwarazm", 62, 40), ("Abbasid caliphate", 44.4, 33.3), ("Ghurid realm", 68, 33), ("Goryeo", 127.5, 37.5),
        ("Kamakura Japan", 136, 35.5), ("Pagan", 95.5, 21), ("Khmer (Angkor)", 104, 13.4), ("Dai Viet", 105.8, 21.5),
        ("Champa", 108.8, 13.5), ("Srivijaya (Malay ports)", 104, -1), ("Tibet (no single ruler)", 89, 31),
        ("Mongol tribes", 104, 47.5), ("Seljuks of Rum", 33, 38.5), ("Ayyubids", 33, 30), ("Chola (waning)", 79.5, 11)],
 1250: [("Mongol Empire (Karakorum)", 102.8, 47.2), ("Ulus of Batu (Golden Horde)", 47.5, 48), ("Southern Song", 116, 28), ("Delhi Sultanate", 77.5, 27),
        ("Abbasid caliphate (to 1258)", 44.4, 33.3), ("Nizari Ismailis (to 1256)", 50.6, 36.4), ("Mamluks (from 1250)", 31.5, 29.5),
        ("Ayyubids (Syria)", 37, 34.5), ("Seljuks of Rum (vassal)", 33, 38.5), ("Goryeo (at war)", 127.5, 37.5), ("Kamakura Japan", 136, 35.5),
        ("Dali (to 1253)", 100.2, 25.6), ("Pagan", 95.5, 21), ("Khmer (Angkor)", 104, 13.4), ("Dai Viet", 105.8, 21.5), ("Champa", 108.8, 13.5),
        ("Tibet (Sakya ties)", 89, 31)],
 1300: [("Yuan (Great Khan)", 112, 34), ("Ilkhanate", 50, 35), ("Golden Horde", 48, 49), ("Chagatai Khanate", 75, 43),
        ("Delhi Sultanate", 77.5, 27), ("Mamluk Sultanate", 33, 29.5), ("Goryeo (Yuan vassal)", 127.5, 37.5),
        ("Kamakura Japan", 136, 35.5), ("Dai Viet", 105.8, 21.5), ("Champa", 108.8, 13.5), ("Khmer (Angkor)", 104, 13.4),
        ("Sukhothai", 99.8, 17), ("Majapahit", 112.4, -7.5), ("Burmese successor states", 95.5, 21),
        ("Tibet (under Yuan patronage)", 89, 31), ("Pandya", 78, 9.8)],
}

ROUTES = [
 dict(n="Overland routes (schematic)", k="land", pts=[(116.4,39.9),(102.8,47.2),(89.2,42.9),(80.9,44.0),(75.99,39.47),(66.97,39.65),(62.19,37.66),(58.8,36.2),(46.29,38.08),(44.4,33.3)]),
 dict(n="Steppe route to the Golden Horde (schematic)", k="land", pts=[(80.9,44.0),(68.3,42.85),(59.1,42.3),(47.5,47.0),(37.6,47.5),(30.5,50.45)]),
 dict(n="Maritime routes (schematic)", k="sea", pts=[(120.17,30.25),(118.6,24.9),(113.3,23.1),(109.1,13.9),(104.5,1.3),(98,5.5),(80.3,6.5),(76.6,8.9),(72,15),(56.45,27.1),(48.0,29.5)]),
 dict(n="Java branch (schematic)", k="sea", pts=[(104.5,1.3),(106.8,-5.5),(112.7,-7.2)]),
]

CENSUS = [
 dict(y=1200, label="c.1200 Southern Song + Jin (registered)", hh=19526273, pop=76335485, est=122300000),
 dict(y=1290, label="1290 Yuan (registered)", hh=13196206, pop=58834711, est=75306000),
]

out = dict(sources=SOURCES, cats=CATS, events=E, links=[dict(a=a, b=b, why=w) for a, b, w in LINKS],
           powers=POWERS, routes=ROUTES, census=CENSUS)
ids = {e["id"] for e in E}
for l in out["links"]:
    assert l["a"] in ids and l["b"] in ids, l
for e in E:
    for s in e["src"]:
        assert s in SOURCES, s
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(here, "asia_map.json")))
out["map"] = m
json.dump(out, open(os.path.join(here, "history_data.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(E), "events", len(LINKS), "links")
