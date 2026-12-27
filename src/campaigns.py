"""Campaigns the GM can follow on the map, in play order. GM page only.
C(id, title, note, stops): each stop is a story ID (<place>.<book><page>). A stop with several IDs separated by
spaces is a choice, and counts as finished when any one of them is. Every story must be one that can be finished."""
L=[]
def C(id,title,note,*stops): L.append(dict(id=id,n=title,note=note,s=[x.split() for x in stops]))
C('sg','Secrets of the Greenwold','Levels 1 to 9, from the first trouble in Mara to the elf king’s rivers.',
 'mara.SG02','mara.SG13','windlass.SG18','zikcamp.SG116','grayhaven.SG23','grayhaven.SG33','grayhaven.SG43','grayhaven.SG53','krakenbay.SG63','blazing.SG73','spire.SG83','newregal.SG93','tanglebrier.SG103')
C('vs','Voyage of the Fallen Star','Levels 1 to 9, by ship across the Great Sea. It opens at the monastery, then returns to Grayhaven for a ship. Scarlet Kate’s Islet is a side trip.',
 'archedsky.VS16','grayhaven.VS13','blazing.VS23','giantspur.VS33','katesislet.VS429','mahnakio.VS43','labryne.VS53','tesora.VS63','grandsol.VS710','soothold.VS712','ethercollege.VS83','vanishing.VS93','gateswest.VS103')
C('iu','Into the Unknown','Levels 1 to 5. The trails after Macandire can be followed in another order. The last stop is a choice of two endings.',
 'farradorkeep.IU14','ironcrad.IU8','macandire.IU17','uruk.IU40','starland.IU28','azaketh.IU47','lakehaven.IU34','unseen.IU34','shadowblade.IU53','dunbhuldar.IU81 stormview.IU67')
C('pv','Path of the Vanished','Levels 1 to 10. The first two stops are the optional prequels.',
 'signal.PV84','orlanoko.PV91','ruinedcity.PV12','lodge.PV20','sanctuary.PV41','korvallent.PV55','temple.PV68','crypt.PV78')
C('jf','Journey Through Fairhaven','Levels 1 to 8. Stop 2 is a choice of road. Stop 4 is the ten possible allies: visit as many as you like, and one is enough to finish it.',
 'fairhaven.JF2','duran.JF109 frostpeak.JF124 wraithwater.JF148 kirk.JF183','fairhaven.JF227',
 'goldenleaf.JF230 sarn.JF241 numidin.JF249 frosthold.JF261 cliffside.JF270 nexusgate.JF283 harmonious.JF295 ironcask.JF321 solitude.JF332 screaming.JF343 mysteries.JF353')
C('kr','The King’s Road','Levels 1 to 20, west to east along the road from Elvesport to the Capital. The order in between is the order on the map.',
 'elvesport.KR12','drownedisle.KR11','g1.KR27','g6.KR32','quickswood.KR54','w1.KR40','g2.KR28','pass2.KR20','g3.KR29','g10.KR36','w2.KR41','g8.KR34','falcutt.KR53','metropolis.KR23','g7.KR33','kr4.KR69','w6.KR46','drownedroad.KR24','g4.KR30','g11.KR37','capital.KR9')
C('oc','The Eye of Chentoufi','Levels 6 to 10, three books long.','chentoufi.O17','chentoufi.O28','chentoufi.OS7','reef.OS27')
C('r3','Rule of Three','The three liches can be hunted in any order.','brennan.R34','kiara.R39','lanius.R312','zama.R318','nexus.R323')
C('ns','Northlands Saga','Levels 1 to 4, in Jarl Olaf’s service. Two books long.','halfstead.SR5','silvermeade.SR5','tor.SR24','icepalace.SI6')
C('lc','The Lost Caravan','Levels 5 to 6, on the trail of a princess lost for fifty years.','palace.TQ84','monastery.TQ88','laketon.TQ96','outland.TQ108')
C('dp','Dungeons+Pop','Levels 1 to 5.','telltale.DP1','derrymead.DP9','grimfate.DP19')
C('ac','D&D Adventure Club','Level 2. Nine short adventures written for children, in three sets of three. The Murk is an optional extra after them.',
 'tumbledowns.A13','tumbledowns.A113','tumbledowns.A122','tumbledowns.A73','tumbledowns.A713','tumbledowns.A723','tumbledowns.A103','shadowdelve.A1014','shadowdelve.A1024')
C('oi','The Secret of Oki Island','Levels 1 to 4, a solo voyage.','portplenty.OI10','brigandsbay.OI50','flotsam.OI77','okiisland.OI96')
