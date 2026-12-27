# Towns from "Fantasy Towns": id, name, col, row, coast?, terrain, population, pdf page, description, leads
T = []
def t(id, name, c, r, terr, pop, page, say, *leads, links=()):
    T.append(dict(id=id, name=name, c=c, r=r, terr=terr, pop=pop, page=page, say=say, leads=list(leads), links=list(links)))

t('apuldram','Apuldram',33,54,'coast',14000,8,"An old spice port of stone archways, booming again on saffron, vanilla and nutmeg. The bazaar smells of everything at once, and most of the real business happens in back alleys and opulent halls.",
 "Repair crews found a doorway in the base of the Statue of Ravinger. The workmen who went in have not come out.",
 "Someone emptied a spice ship in port, fast and clean. The port authority wants investigators who don't mind bending the law.",
 "Two merchant houses are close to open war. The council wants arbiters; the houses want muscle.", links=['bukofa','mirabel'])
t('asterleigh','Asterleigh',34,7,'coast',17000,9,"A dwarven port of cyclopean stone, shipping steel, iron and slate to other kingdoms. Clan quarrels slow everything except the brewing.",
 "The famous warship Sheer Lance lies wrecked just off the harbor, and the town really does not want anyone diving on it.",
 "A captain needs guards while a precious cargo crosses the city.",
 "A quarry owner has lost touch with a prospecting team in distant hill country.", links=['ironhill','aganatha'])
t('brime','Brime',4,25,'coast',5000,12,"A homey timber-built halfling seaport inside stone walls. The King's Stone in the square marks where the last absolute monarch signed his power away.",
 "A halfling merchant needs caravan guards for a short, safe trip. Oddly, no local will take the job.",
 "A ship wants hands for a few months of coasting and trading, home by winter.",
 "Old chalk tunnels have turned up, and the new owner wants them explored before she mines.", links=['lavington'])
t('charwelton','Charwelton',22,34,'plain',2000,13,"Once a baron's private estate above a gentle river. An influx of elves is waking the sleepy place up.",
 "A pitch-sealed bucket pulled from the river held an ancient book nobody can read. The Baroness wants it carried to an elven scholar far away.",
 "An elf mint farmer pays well for one week of harvest work.",
 "Travelers were robbed on the road in, and there is a reward for the robbers.", links=['draycott','riversend'])
t('colston','Colston Basset',3,20,'coast',8000,16,"Founded by escaped slaves nearly four centuries ago and still a haven for people on the run. Timber made it rich.",
 "A museum was burgled for one thing: a sea captain's gold lapel pin covered in strange symbols.",
 "Someone will pay to have a hidden compartment in the Falcon Throne searched. It stands in the best-guarded room in town.",
 "A logjam upriver has caught on something that wasn't there before.", links=['stonea','sanctuary'])
t('cratendune','Cratendune',24,29,'hill',15000,17,"A hilltop city above a river valley, a haphazard mix of stone and wood. Its sacred Everburning Flame has always burned in the square.",
 "The Everburning Flame is shrinking, and prophecy says the city falls when it dies. The monks want the tunnels under it searched, quietly.",
 "The Lost Key Inn had a fire. The innkeeper is sure it was arson.",
 "A stoneworker vanished at the Cave Tomb with the founders' festival a week away.", links=['deepking','pass'])
t('cumbria','Cumbria',20,20,'plain',1000,20,"A town that grew up around one inn. The Black Lion's owner runs the place in all but name, and a new bridge has just opened.",
 "The new bridge ruined the ferryman. He swore revenge and disappeared.",
 "A nameless traveler was found dead in his room. The innkeeper wants to know who to tell.",
 "Travelers keep getting robbed on the approach road.", links=['midnighttree','grimspire'])
t('dartmoor','Dartmoor',34,37,'plain',36000,21,"Farm-country philosophers struck diamonds. The old city is colonnades and lecture halls; the new one is hasty timber.",
 "The Star of Mymor, a 57-carat diamond, has been stolen. The gates are sealed until it is found.",
 "Claim jumpers are threatening a lone prospector.",
 "A small gang planning to rob a diamond mule train could use a few extra hands.", links=['hainstone','rycote'])
t('draycott','Draycott',18,25,'forest',6000,24,"An elven city of curved wood, older than human memory. Wizards travel far to read in its library.",
 "A rare book has been stolen from the Draycottian Library.",
 "Someone has threatened the Aelothia Winery just before its big tasting.",
 "Renovation at the college of magic broke through into unmapped tunnels.", links=['odeum','holt','solanna'])
t('emberton','Emberton',13,49,'coast',16000,25,"White stone mansions, all paid for by gold. The Alden Library is one merchant's private collection, and he is particular about guests.",
 "Alden opens his library only to whoever recovers a special nugget a rival stole years ago.",
 "A merchant needs guards between her shop and the port. Should be easy.",
 "The Duchess wants adventurers to toughen up her painfully shy son before his matchmaking season.", links=['shalford','baylor'])
t('enstone','Enstone',3,14,'coast',7000,28,"Tar pits and good fishing, seventy-five years old and sealed in pitch from floor to roof. The Deep River Inn does a famous fried fish.",
 "A widow needs help before creditors take her boat and her home.",
 "The tar works needs hands for a big shipment. Dirty job, good pay.",
 "A cylinder dredged from the tar held a map. The owner will pay someone to follow it.", links=['bogpeople','stormcaller'])
t('flaunden','Flaunden',18,37,'hill',5000,29,"Marble streets on a hill, at peace for generations, ruled by whoever is judged the reigning Genius. There is always a debate on in the Forum.",
 "A relic in the first Genius's tomb could save a girl's life. You'll have to win the debate to get in.",
 "A hatch has been found on the Great Bridge that no record mentions.",
 "A textile merchant needs guards for an easy run to the next city.", links=['brennan','fetterwald'])
t('fleet','Fleet Marston',9,35,'plain',6000,32,"A gnome town painted white, green and yellow in a quiet river valley, governed by an elected Fixer. Thirty-odd curiosity shops sell trinkets and inventions.",
 "The trinket you need is in one of thirty shops. Nobody knows which, or at what price.",
 "Burglaries plague the south side, and the Fixer has posted a reward.",
 "The Roasted Hen's best milking cow has been stolen.", links=['lanius'])
t('freake',"Freake's Ground",7,17,'plain',3000,33,"Land won in an old war by the Freake family, who have ruled it ever since. The stones are crumbling and the ambitious are restless.",
 "Two outlying families are dead and the signs point to goblins. The town is near panic.",
 "A businessman wants help persuading the council to let him dig for gold in town.",
 "Rats are pouring up from the Red Boar Inn's cellar. Something is driving them.", links=['usurper','bloodstone'])
t('garendon','Garendon',26,24,'hill',400,36,"The walled manor of a proud dwarven family, plain stone set with ingenious iron gates. The Iron Ring Inn is the heart of it.",
 "The innkeeper pays well for a special wood from the forest. No local will fetch it.",
 "Rangers meet at the inn every night, and people whisper that trouble is coming.",
 "There may have been piracy just down the river.", links=['deepking','roughrun'])
t('munden','Great Munden',20,46,'coast',62000,37,"The world's great seat of magical learning, and its largest city. The Archmage of the University has ruled for over two centuries, over arched streets, tea houses and spires tipped with observatories.",
 "An experiment has loosed three-inch micro-dragons, and a district may burn.",
 "Athelstan's Tomb has grown a door. A rhyme says the key is in the Cathedral of Books.",
 "Old Claibourne's ghost paces near his statue, mourning an unfinished quest.", links=['raganni','draycott','eclipsed'])
t('grimston','Grimston Hill',38,37,'hill',500,40,"A glassblowers' town beside the sand deposits at the desert's edge, crowned by a five-story spire of metal and glass.",
 "Someone in distress has climbed the spire and needs help down.",
 "A glass orb set on the spire at sunrise will show a map to an ancient library. The spire is closed.",
 "A note in the Jumping Donkey's wine cellar mentions a hidden door and treasure.", links=['barenna','sunspire'])
t('hainstone','Hainstone',42,46,'coast',7000,41,"The seaport that ships the interior's diamonds, a five-century jumble of stone and wood.",
 "A client wants the Star of Hainstone, all 37 carats, out of the baron's residence.",
 "The Monument of Tarrant looks vandalized, but the damage suggests something broke out.",
 "A ship full of valuables sank near the port and the owner is hiring divers.", links=['dartmoor','korvallent'])
t('hallowtree','Hallowtree',15,30,'forest',350,44,"A drowsy village in the shadow of an elven family's walled manor. They have guarded the Tome of Delwyn for generations.",
 "You need the Tome of Delwyn. Ask nicely, or sneak in.",
 "The lord and lady pay explorers to find something worth exploiting nearby.",
 "The Playful Unicorn Inn is for sale, and the only buyer can't afford it.", links=['derrymead','pavilion'])
t('haughton','Haughton',11,30,'plain',1500,45,"Rebels overthrew a despot ten years ago, then turned on each other. Now it is burned-out streets, fortified compounds and a thriving black market.",
 "Somebody has to restore order, by treaty or by force.",
 "The illegal goods on your list can only be bought here, one faction at a time.",
 "A faction is holding traveling nobles hostage.", links=['guildmaster','blacktears'])
t('holt','Holt',21,29,'forest',2000,48,"Elves and humans founded it together thirty years ago on one principle: the law. The First Arbiter's rulings are final.",
 "One of the party stands accused of a crime. The rest are appointed as the defense.",
 "The Waybread Inn is drowning in debt and could be yours.",
 "There's been a murder and everyone knows everyone, so the Arbiter wants outsiders to investigate.", links=['draycott','gardenstat'])
t('houndtor','Hound Tor',11,18,'plain',450,49,"A quiet farming village of gnomes and halflings, walled since a bandit raid twenty years ago. Nothing to see but a very good pint.",
 "One morning five hundred bandits are camped outside.",
 "While mending a fallen wall, someone finds a box holding a map and a key.",
 "The heartbroken blacksmith begs for help with his courtship.", links=['cursedforest'])
t('imber','Imber',35,24,'plain',17000,52,"An elven river city ruled by a Khan, exporting silk and ink. A half-melted stone marks where two dragons once fought.",
 "The Khan pays a bounty for every rare butterfly brought to the Royal Butterfly House.",
 "A claw from the dragon battle is said to survive somewhere. The smiths would make it a fine sword.",
 "The Ailmar Ink Company has too much stock and will sell cheap to anyone who can haul it.", links=['elfwedding','ossington'])
t('kelmarsh','Kelmarsh',33,42,'plain',23000,53,"An elven-founded spice hub that has changed hands for centuries. The elves hold it again and guard it jealously.",
 "A wizard will trade a favor for a list of particular spices.",
 "The ghost of Queen Evanrona begs for help by night. Nobody can quite remember her words.",
 "Workers have found a shaft beside the healing Reflecting Pool.", links=['parbold','lewarewich'])
t('knave','Knave Hill',4,33,'coast',950,56,"A gnome village where river meets sea, run by one steward and a ridiculous number of committees.",
 "A burning ship limped in, attacked by strange river folk. Someone must go upriver.",
 "Namel pays well for rare gnomish gadgets.",
 "A wizard needs potion ingredients from the countryside.", links=['lonelycove','fleet'])
t('lewarewich','Lewarewich',38,41,'plain',24000,57,"Ancient beyond memory, built on lapis and cinnamon behind vine-covered walls. The monarchs sit on a throne of solid lapis.",
 "A drunk merchant has let slip the date of the largest lapis shipment ever. Guard it or take it.",
 "A giant egg was dug up with instructions: carry it to a certain mountain to hatch.",
 "Edda's Jewelry Emporium has been robbed.", links=['mirabel','topworld'])
t('lavington','Little Lavington',8,23,'plain',650,60,"A sleepy halfling village of mushrooms and pipe leaf. Its wall dates from the Great Keening, decades ago.",
 "A leaf merchant wants caravan guards, just to the next town.",
 "A gang outside town is squeezing the innkeeper, and the Sheriff is afraid of them.",
 "Three house fires in one month is not normal.", links=['proudheart','brime'])
t('meering','Meering',26,38,'plain',20000,61,"A sprawling farm-and-gem city built where elves and dwarves each once had one. Nobody knows what happened to theirs.",
 "The centuries-old Well of Carrington has gone dry. Someone has to climb down.",
 "Monument Hill has been torn open, as if something burst out of the ground.",
 "The Westby Inn is on fire as you walk in.", links=['millard','ironhill'])
t('midley','Midley',15,21,'plain',320,64,"Somewhere to sleep on the way to somewhere else, with three inns and not much more.",
 "The Moon Under Water needs a new cellar dug. Easy work.",
 "A forgotten bag holds a map, seven marked daggers, two huge diamonds, a list of names and an elvish book.",
 "At Thurlow's the innkeeper and a guest are about to come to blows.", links=['houndtor','derrymead'])
t('mirabel','Mirabel',38,46,'plain',11000,65,"A gnome-flavored trade city scented by balm orchards, sitting on a maze of spice cellars.",
 "Goods, and now a worker, have vanished in the Spice Cellars.",
 "A shipment of balm is urgently needed elsewhere and every regular driver is busy.",
 "A map to a ruined city was found in the Tower of Nara. The Grand Overseer is holding a contest for it.", links=['ruinedcity','lewarewich'])
t('ossington','Ossington',38,22,'plain',4000,68,"Home of the elven priest-weavers of Os, who make some of the finest cloth in the world. Their Festival of the Arts draws performers from everywhere.",
 "Enter the festival: the grand prize is a golden crown and a house.",
 "A collector wants a statue from the Temple of Os and asks for “creative solutions”.",
 "Someone is murdering the festival's contestants.", links=['imber'])
t('overstone','Overstone',31,21,'hill',420,69,"A small, imposing granite town that one dwarven family has ruled for generations.",
 "Rodents keep coming through a crack in the High Stone Inn's cellar. The owners want the wall down.",
 "The bakery is short-handed and needs deliveries made as far as the outlying farms.",
 "A jeweled gold-and-silver cylinder came out of the quarry, from very deep down.", links=['lostforge','roughrun'])
t('parbold','Parbold',37,50,'coast',4500,72,"The region's new gateway for imported spice, with shipments landing daily and caravans leaving as fast.",
 "Derward's Book Shoppe pays bounties for certain rare books.",
 "Demand inland is so high that merchants are selling whole caravan routes.",
 "The Hilt and Blade Inn is looking for investors.", links=['kelmarsh','temple'])
t('rutland','Rutland',4,40,'coast',1800,73,"A squat, wooden harbor town, about a century old and going nowhere, beside a vast system of sea caves.",
 "A gold coin of unknown make washed out of the Seaside Caves after a storm.",
 "The key to an abandoned tower is said to lie under the sacred Corin Slab, where digging is banned.",
 "A captain invites buyers aboard to view a very valuable cargo.", links=['caldera'])
t('rycote','Rycote',34,33,'plain',5000,76,"A beautiful, mixed city built from the marble of the ancient one below it. The catacombs run for miles.",
 "Neighbors act like strangers, and search parties sent into the catacombs don't return.",
 "Large wet footprints have been seen around the Pool of Daralis.",
 "A businessman will pay for maps of the unexplored sections.", links=['wykeham','camp'])
t('shalford','Shalford',7,46,'coast',12000,77,"A modest seaport until gold was found twelve years ago. Now it is a boomtown with a boomtown's crime.",
 "Claim jumpers are after a poor prospecting family.",
 "The Bromley winery's new vintage is killing people.",
 "A madman swears the royal Ulfred Stone is a box from another world.", links=['guildmaster','emberton'])
t('stagenhoe','Stagenhoe',17,33,'plain',1500,80,"One inn, one brewery and the famous Stagen Lager. If you're short of coin, there's always work at the Merry Dragon.",
 "The brewery always has a job going.",
 "The blacksmith's horse has bolted, and there's a reward.",
 "A delivery of bottles is late, and a whole batch of lager will spoil without it.", links=['brennan','flaunden'])
t('stonea','Stonea Camp',14,26,'forest',220,81,"Five years old, all mud and bunkhouses, and full of grumpy loggers.",
 "Some of the men swear the trees are moving.",
 "Nothing gets done until the pancake contest is over. You may as well enter.",
 "A forest imp has taken every child in camp.", links=['thecircle','colston'])
t('stormsworth','Stormsworth',32,29,'plain',4000,84,"Conquered more than once, it decided never again. Now it trains soldiers and exports small mercenary companies.",
 "You need to hire a company here to save another town.",
 "Its masters teach their skills to outsiders who prove worthy.",
 "A desperate delegation has been turned away and will take anyone with a blade.", links=['camp','gorgo'])
t('strixton','Strixton',7,28,'plain',400,85,"A halfling family's country manor for centuries. Idle chatter and a foamy pint are the main attractions.",
 "Strange guests wrecked their rooms at the Lazy River and left without paying.",
 "The Oak Tree's tea has been robbed twice this month. Someone knows the schedule.",
 "The Lord and Lady's only child is gravely ill.", links=['worlingham','greensanctum'])
t('throcking','Throcking',13,36,'plain',475,88,"A practical little market town for the surrounding farms. The status quo hasn't moved in decades.",
 "The new mayor is looking for investors.",
 "Bandits are working their way down the road toward town.",
 "A mother still wants justice for a murder everyone else stopped mentioning twenty years ago.", links=['sycamore','kiara'])
t('venonis','Venonis',28,46,'plain',2000,89,"A mud-brick town growing fast on the world's new taste for cloves.",
 "A blight is spreading through the clove plants.",
 "A ship leaves tomorrow for far ports with room aboard.",
 "A merchant wants to beat his rival, legally but without mercy.", links=['bukofa','wandon'])
t('vernemeton','Vernemeton',47,8,'coast',8000,92,"A gem port split into four quarters, each under its own Tetrarch. Its sacred Ulrika Tree is tended by monks.",
 "The Ulrika Tree is dying. Healing sap can only come from its twin, in the mountains.",
 "The Odella Shrine's cellar has a magically sealed door.",
 "Gresham's Smithy pays good wages for errands.", links=['outland','bloodstone'])
t('wainscarre','Wainscarre',38,29,'plain',9000,93,"Silk and dye made this city in only fifty years. It has jousting grounds, silkworm farms and a taste for spectacle.",
 "The Queen's champion has been poisoned, and she needs a new one plus the culprit.",
 "The Dew Drop Inn's bard is ill and the Queen arrives tonight.",
 "Two gangs are fighting over one dye shipment.", links=['camp','imber'])
t('wandon','Wandon',27,42,'plain',3500,96,"Center of the sugar trade, and of the fast-growing faith of Fayre.",
 "The town will equip anyone willing to explore upriver and report back.",
 "An ogre is terrorizing the countryside.",
 "People have seen a ghost boat going downriver by night.", links=['venonis','marsh'])
t('westrill','Westrill',25,14,'coast',5500,97,"An austere fortress of a seaport under a palace built over many generations. The old battlefield nearby is holy ground.",
 "The king touched a sword dug up on the battlefield and hasn't been himself since.",
 "A local hero is dying for want of medicine.",
 "The quays are sinking into the sea.", links=['northwood','harrowfar'])
t('wollenwick','Wollenwick',53,31,'coast',3000,100,"Elves settled this river delta five centuries ago and built in elegant, light-filled wood. Humans have since built in brick around the edge.",
 "The consul's magic Elf Ring goes on display a few days each week. Thieves have noticed.",
 "Symbols on the Statues of Odella are said to map her lost workshop.",
 "Fire breaks out, and afterwards people start asking how.", links=['starland','chentoufi'])
t('wordwell','Wordwell',9,41,'hill',535,101,"Low limestone houses half sunk in the earth, built around hot springs that never cool.",
 "Nobody has found the key to the Lost Key Inn's strange box.",
 "Kobolds are surging out of the Restful Inn's cellar as you arrive.",
 "House-builders have broken into a big natural cave.", links=['caldera','zama'])
t('worlingham','Worlingham',10,26,'plain',485,104,"Halflings have lived here since before anyone remembers. Good bread, cold beer, and a few families quietly moving away.",
 "Wolves are raiding the farms. One witness says the wolf was huge, and red.",
 "A farmer will lose his land unless the harvest comes in.",
 "The old hermit says the dam upriver is failing. He always says that.", links=['proudheart','greathunt'])
t('wykeham','Wykeham',29,37,'hill',6000,105,"A city perched on the burial mounds of an unknown people. Digging is regulated and smuggling is an industry.",
 "Dallin pays extremely well for artifacts.",
 "Under the mounds lies a vast tomb with a massive sarcophagus.",
 "A smuggler needs help getting special pieces past the authorities.", links=['rycote','nexus'])
