"""Sound FX batch 003 (2026-12-14): the slot list.
A slot is (final human name, category, search alternatives separated by '|', min seconds, max seconds, electronic_ok).
The search alternatives are Freesound text queries; a candidate only counts when EVERY word of the alternative that found it
appears in its title or tags. Names must be new, human and unnumbered (tools/sfx_batch.py check enforces it).
Run:  python3 tools/sfx_batch.py curate 003 && pick 003 && process 003 && check 003 && publish 003
"""
BATCH = '003'
DATE = '2026-12-14'
S = []
def a(cat, rows):
    for r in rows: S.append((r[0], cat, r[1], r[2], r[3], (r[4] if len(r) > 4 else False)))

a('whoosh', [
 ('Rope Swing', 'rope swing|rope whoosh', .2, 3), ('Bat Swing', 'bat swing|baseball swing|bat whoosh', .2, 3), ('Boomerang Throw', 'boomerang', .3, 4),
 ('Bullet Whiz', 'bullet whiz|bullet pass|bullet flyby|bullet whizz', .2, 3), ('Helicopter Pass', 'helicopter flyby|helicopter pass|helicopter fly', 1, 8),
 ('Train Pass By', 'train pass by|train passing|train flyby|train pass', 1, 9), ('Motorbike Pass', 'motorcycle pass|motorbike pass|motorcycle flyby|motorbike fly', 1, 8),
 ('Umbrella Open', 'umbrella', .2, 3), ('Sword Unsheath', 'sword draw|sword unsheath|sword sheath|sword pull', .2, 3), ('Golf Swing', 'golf swing|golf club swing|golf club', .2, 3),
 ('Towel Snap', 'towel snap|towel whip|towel flap|towel', .2, 3), ('Curtain Pull', 'curtain', .3, 5), ('Rocket Launch', 'rocket launch|rocket|firework rocket', 1, 8),
 ('Frisbee Throw', 'frisbee', .2, 4), ('Hand Fan Flick', 'hand fan|folding fan|fan flick', .2, 3), ('Jump Rope', 'jump rope|skipping rope|skipping', .5, 6),
])
a('cinematic', [
 ('Bass Drop', 'bass drop|sub drop|low drop', .5, 6, True), ('Braam Horn', 'braam|brass horn low|low brass', .5, 7), ('Horror Sting', 'horror sting|scary sting|horror stinger|stinger', .3, 6),
 ('Suspense Pulse', 'heartbeat|suspense|pulse', .5, 7), ('Drone Rumble', 'rumble|drone', 1, 8), ('Timpani Roll', 'timpani roll|timpani', .5, 6),
 ('Orchestral Swell', 'orchestra swell|orchestral swell|string swell|swell', 1, 8), ('String Riser', 'string riser|strings rise|violin rise|riser', 1, 8),
 ('Sword Clash', 'sword clash|swords clash|sword fight|swords', .3, 5), ('War Horn', 'war horn|battle horn|viking horn|horn call', .5, 8),
 ('Tape Stop', 'tape stop|record slow down|power down|slowdown', .3, 5, True), ('Lightning Strike', 'lightning strike|thunder crack|thunderclap', .5, 8),
 ('Earthquake Rumble', 'earthquake|rumbling', 1, 8), ('Pipe Organ Chord', 'organ chord|pipe organ|organ', .5, 8), ('Cello Swell', 'cello', .5, 8), ('Harp Reveal', 'harp', .5, 8),
])
a('impact', [
 ('Door Slam', 'door slam', .2, 4), ('Heavy Thud', 'thud|heavy thud', .2, 4), ('Wood Smash', 'wood smash|wood break|wood crack|wood snap', .2, 4),
 ('Glass Shatter', 'glass shatter|glass break|glass smash', .3, 5), ('Metal Clang', 'metal clang|metal hit|clang', .3, 5), ('Anvil Strike', 'anvil', .2, 5),
 ('Car Door Slam', 'car door', .2, 3), ('Rock Crash', 'rock fall|rocks falling|rock smash|stone drop|rocks', .3, 6), ('Explosion Blast', 'explosion', .5, 8),
 ('Slap Hit', 'slap', .1, 2), ('Bowling Strike', 'bowling', .5, 6), ('Hammer Hit', 'hammer hit|hammer', .2, 4), ('Watermelon Smash', 'watermelon', .2, 4),
 ('Baseball Bat Crack', 'bat crack|baseball hit|bat hit', .1, 3), ('Pillow Thump', 'pillow', .1, 3), ('Cannon Shot', 'cannon', .5, 8), ('Gate Slam', 'gate slam|iron gate|gate', .2, 5),
 ('Kick Drum Thump', 'kick drum|kick', .1, 3), ('Dumpster Lid Bang', 'dumpster|lid bang|bin lid', .2, 4),
])
a('notify', [
 ('Door Chime', 'door chime|doorbell chime|shop bell|shop door', .3, 5), ('Tubular Bell', 'tubular bell|tubular bells', .5, 8), ('Vibraphone Note', 'vibraphone|vibes', .3, 6),
 ('Harp Pluck', 'harp pluck|harp note|harp', .2, 5), ('Steel Drum Note', 'steel drum|steelpan|steel pan', .2, 5), ('Tibetan Bell', 'tibetan bell|tibetan', .5, 8),
 ('Microwave Done', 'microwave', .3, 6), ('Kitchen Timer', 'kitchen timer|egg timer|timer', .3, 6), ('Ship Bell', 'ship bell|ship', .3, 6), ('Sleigh Bells', 'sleigh bells|sleigh bell', .3, 6),
 ('Celesta Note', 'celesta|celeste', .2, 6), ('Handpan Note', 'handpan|hang drum|hang', .2, 6), ('Bell Tree', 'bell tree|mark tree', .3, 6), ('Pizzicato Pluck', 'pizzicato', .1, 3),
 ('Ukulele Strum', 'ukulele', .3, 6), ('Music Box Chime', 'music box', .3, 6), ('Piano Key Ping', 'piano note|piano key|piano', .2, 5), ('Cowbell Clank', 'cow bell|bell clank|bells', .2, 4),
])
a('pop', [
 ('Champagne Pop', 'champagne', .2, 4), ('Gum Bubble Pop', 'bubble gum|chewing gum|gum', .1, 3), ('Bubble Burst', 'bubble burst|bubble pop|soap bubble', .1, 3),
 ('Cheek Pop', 'cheek pop|cheek', .05, 2), ('Bottle Cap Pop', 'bottle cap', .1, 3), ('Toaster Pop', 'toaster', .2, 4), ('Slime Squish', 'slime|squish|squelch', .2, 4),
 ('Water Drip Echo', 'drip echo|cave drip|water drip|drip', .2, 5), ('Boiling Pot', 'boiling', 1, 8), ('Lip Smack', 'lip smack|kiss smack|smack', .05, 2),
 ('Balloon Squeak', 'balloon rub|balloon squeak|balloon', .2, 4), ('Soda Fizz', 'seltzer|soda fizz|fizz', .5, 6), ('Dive Splash', 'water splash|dive|splash', .3, 5),
 ('Marble Plink', 'marble', .1, 3), ('Ice Cube Clink', 'ice cubes|ice cube|ice', .2, 5), ('Raindrop Plip', 'raindrop|rain drop|plip', .1, 3),
])
a('cartoon', [
 ('Cartoon Gulp', 'gulp|swallow', .1, 3), ('Squeaky Toy', 'squeaky toy|squeak toy|dog toy|squeak', .1, 3), ('Tickle Giggle', 'tickle', .3, 5),
 ('Kids Yay', 'kids yay|children cheer|yay|kids cheer', .3, 5), ('Baby Coo', 'baby coo|baby babble|baby', .3, 5), ('Raspberry Blow', 'raspberry|blowing raspberry|raspberries', .2, 4),
 ('Wolf Whistle', 'wolf whistle', .3, 4), ('Hiccup', 'hiccup|hiccups', .1, 3), ('Sneeze', 'sneeze', .2, 3), ('Big Yawn', 'yawn', .5, 5), ('Slurp Drink', 'slurp', .2, 4),
 ('Apple Crunch', 'apple crunch|crunch|bite', .1, 3), ('Baby Rattle', 'rattle', .2, 5), ('Wind Up Toy', 'wind up|windup|toy', .3, 6), ('Cuckoo Clock', 'cuckoo', .5, 8),
 ('Marbles Spill', 'marbles', .5, 6), ('Bike Horn Honk', 'bike horn|bicycle horn|squeeze horn|honk', .1, 3), ('Squeaky Shoes', 'squeaky shoes|squeaky footsteps|squeaky', .3, 5),
 ('Toy Piano Plink', 'toy piano', .2, 5), ('Jingle Shake', 'jingle bells|shaker|jingle', .3, 5),
])
a('comedy', [
 ('Evil Laugh', 'evil laugh|villain laugh|maniacal', .5, 6), ('Witch Cackle', 'cackle|witch laugh|witch', .5, 6), ('Long Sigh', 'sigh', .3, 5), ('Throat Clear', 'throat clear|clearing throat|cough', .2, 4),
 ('Ouch Yelp', 'ouch|yelp', .2, 3), ('Yeehaw', 'yee haw|yeehaw|yahoo', .3, 4), ('Group Giggles', 'girls giggle|giggles|giggle', .5, 6), ('Tongue Tsk', 'tongue click|tsk|tut', .1, 3),
 ('Screaming Goat', 'screaming goat|goat scream|goat', .5, 6), ('Nervous Laugh', 'nervous laugh|awkward laugh|laugh', .3, 5), ('Crowd Whoa', 'whoa|woah|wow', .3, 5),
 ('Big Cheer Yes', 'yes yeah|yes|yeah', .3, 4), ('Blowing a Kiss', 'blow kiss|blowing kiss|kiss', .1, 3),
])
a('ui', [
 ('Velcro Rip', 'velcro', .2, 4), ('Lighter Flick', 'lighter', .1, 3), ('Match Strike', 'match strike|matchstick|match', .3, 4), ('Rubber Stamp', 'rubber stamp|stamp', .1, 3),
 ('Ratchet Click', 'ratchet', .3, 4), ('Padlock Click', 'padlock|lock click', .1, 3), ('Seatbelt Click', 'seatbelt|seat belt', .1, 3), ('Drawer Slide', 'drawer', .2, 4),
 ('Tape Rip', 'tape rip|duct tape|tape', .3, 4), ('Marker Squeak', 'marker|whiteboard', .3, 5), ('Spray Can Shake', 'spray can|spray paint|spray', .3, 6),
 ('Calculator Tap', 'calculator', .1, 3), ('Remote Click', 'remote control|remote', .05, 2), ('Rotary Dial', 'rotary', .5, 6), ('Plastic Bag Rustle', 'plastic bag|rustle', .3, 5),
 ('Stopwatch Click', 'stopwatch', .05, 3), ('Metronome Tick', 'metronome', .5, 6), ('Mouse Wheel Scroll', 'scroll wheel|mouse wheel|scroll', .2, 4), ('Screen Tap Glass', 'touchscreen|touch screen|phone tap', .05, 2),
])
a('game', [
 ('Dice Roll', 'dice', .3, 5), ('Card Shuffle', 'card shuffle|shuffling cards|shuffle cards|shuffle', .5, 6), ('Poker Chips', 'poker chips|casino chips|chips', .2, 5), ('Slot Machine', 'slot machine|slots', 1, 8),
 ('Pinball Bumper', 'pinball', .3, 6), ('Roulette Wheel', 'roulette', 1, 8), ('Treasure Chest Open', 'treasure chest|chest open|chest', .5, 6), ('Domino Fall', 'domino|dominos|dominoes', .5, 8),
 ('Prize Wheel', 'prize wheel|wheel of fortune|spinning wheel|wheel', 1, 8), ('Jackpot Coins', 'jackpot|coins falling|coin shower|coins', .5, 8), ('Chess Move', 'chess', .1, 3),
 ('Puzzle Cube Twist', 'rubik|puzzle cube|cube', .3, 5), ('Key Unlock', 'unlock|key lock|key', .2, 4), ('Power Up Sweep', 'power up|powerup|power-up', .3, 4, True),
 ('Game Over Fail', 'game over|fail', .5, 5, True), ('Arcade Joystick', 'joystick|arcade', .1, 4), ('Mahjong Tiles', 'mahjong|tiles', .3, 6), ('Level Complete', 'level complete|stage clear|level', .5, 5, True),
])
a('magic', [
 ('Fairy Twinkle', 'twinkle|fairy', .5, 6), ('Spell Cast', 'spell cast|spell|spellcast', .5, 6), ('Magic Poof', 'poof', .2, 4), ('Harp Glissando', 'harp glissando|harp gliss|glissando', .5, 7),
 ('Sparkle Shimmer', 'sparkle|shimmer', .5, 6), ('Chime Cascade', 'wind chimes|chimes|chime', .5, 7), ('Potion Bubbling', 'potion|cauldron', .5, 7), ('Teleport Zap', 'teleport', .3, 5, True),
 ('Fireball Cast', 'fireball|fire whoosh|flame', .3, 6), ('Ice Crack', 'ice crack|ice freeze|freeze', .3, 6), ('Lightning Zap', 'electric zap|electricity|zap', .2, 5),
 ('Angel Choir', 'angel|choir shimmer', .5, 8), ('Ghost Moan', 'ghost|spooky', .5, 7), ('Dragon Roar', 'dragon', .5, 8), ('Monster Growl', 'monster growl|monster', .5, 6),
 ('Crystal Charge', 'crystal', .5, 6), ('Shapeshift Morph', 'morph|transform', .3, 6, True), ('Healing Glow', 'heal|glow', .5, 7),
])
a('animals', [
 ('Duck Quack', 'duck quack|duck', .2, 4), ('Rooster Crow', 'rooster', .5, 6), ('Cat Meow', 'cat meow|meow', .2, 4), ('Dog Bark', 'dog bark|bark', .2, 4), ('Cow Moo', 'cow moo|moo', .5, 6),
 ('Sheep Bleat', 'sheep bleat|sheep', .3, 5), ('Pig Oink', 'pig oink|oink|pig', .3, 5), ('Horse Neigh', 'horse neigh|neigh|horse', .5, 6), ('Owl Hoot', 'owl hoot|owl', .5, 6),
 ('Frog Ribbit', 'frog ribbit|frog', .3, 6), ('Lion Roar', 'lion roar|lion', .5, 8), ('Elephant Trumpet', 'elephant', .5, 8), ('Monkey Chatter', 'monkey', .3, 6),
 ('Wolf Howl', 'wolf howl|howl|wolf', .5, 8), ('Seagull Cry', 'seagull', .3, 6), ('Dolphin Clicks', 'dolphin', .3, 6), ('Crow Caw', 'crow caw|crow', .3, 5), ('Bee Buzz', 'bee buzz|bee|bumblebee', .5, 6),
 ('Hen Cluck', 'hen cluck|chicken|hen', .3, 5), ('Parrot Squawk', 'parrot', .3, 5), ('Donkey Bray', 'donkey', .5, 6), ('Turkey Gobble', 'turkey gobble|turkey', .3, 5), ('Whale Song', 'whale', 1, 8),
 ('Bear Growl', 'bear growl|bear', .5, 6), ('Mouse Squeak', 'mouse squeak|mouse', .1, 3), ('Goat Bleat', 'goat bleat|goat', .3, 5), ('Pigeon Coo', 'pigeon', .3, 6), ('Horse Gallop', 'gallop', .5, 6),
 ('Cat Purr', 'purr', 1, 8), ('Puppy Whimper', 'puppy', .3, 6),
])
a('ambience', [
 ('Waterfall', 'waterfall', 6, 180), ('Rain on a Tent', 'rain tent|rain roof|rain on roof|rain', 6, 180), ('Snowy Wind Howl', 'blizzard|wind howl|howling wind', 6, 180), ('Train Station', 'train station|railway station', 6, 180),
 ('City Traffic', 'traffic', 6, 180), ('Cave Drips', 'cave', 6, 180), ('Crowd Chatter', 'crowd chatter|crowd murmur|restaurant|crowd', 6, 180), ('Subway Ride', 'subway|metro', 6, 180),
 ('Harbour Morning', 'harbour|harbor|port', 6, 180), ('Frog Pond Night', 'frogs|pond', 6, 180), ('Market Bustle', 'market', 6, 180), ('Swimming Pool', 'swimming pool|pool', 6, 180),
])

# ---- round 2: more of what creators use daily (cinematic openings / risers / hits / impacts / whooshes / dings) ----
a('cinematic', [
 ('Epic Drum Hit', 'epic drum|big drum|war drum|drum hit', .3, 6), ('Reverse Hit', 'reverse hit|reverse crash|reversed', .5, 7), ('Cinematic Hit', 'cinematic hit|impact hit|trailer', .3, 7),
 ('Dark Swell', 'dark swell|dark', 1, 8), ('Trailer Riser', 'riser', 1, 8), ('Stinger Hit', 'sting|stinger', .3, 5), ('Whoosh Hit', 'whoosh hit|whoosh impact|hit whoosh', .5, 6),
 ('Distant Thunder', 'distant thunder|thunder rumble|thunder', 1, 8), ('Gong Crash', 'gong', .5, 8), ('Choir Hit', 'choir hit|choir stab|vocal hit', .3, 6), ('Reverb Boom', 'boom reverb|reverb boom|boom', .5, 8),
 ('Rising Whoosh', 'rising whoosh|riser whoosh|rising', 1, 7), ('Suspense Strings', 'suspense strings|tension strings|strings', 1, 8), ('Doom Bell', 'doom bell|death bell|bell toll|toll', 1, 8),
 ('Door Creak', 'creak|creaking door', .5, 6), ('Wind Gust Open', 'wind gust|gust', 1, 8), ('Heartbeat Slow', 'heartbeat', .5, 8), ('Build Up', 'build up|buildup|build-up', 1, 8), ('Metal Hit Reverb', 'metal hit|metal reverb', .3, 6),
])
a('impact', [
 ('Metal Slam', 'metal slam|metal door|metal hit', .2, 5), ('Wood Slam', 'wood hit|wood slam|wooden', .1, 4), ('Concrete Smash', 'concrete|stone hit|stone', .2, 5), ('Punching Bag Hit', 'punching bag|boxing bag|bag hit', .1, 3),
 ('Brick Fall', 'brick', .2, 5), ('Plate Smash', 'plate smash|plate|ceramic|dish', .2, 5), ('Metal Pipe Hit', 'pipe hit|metal pipe|pipe', .2, 5), ('Trash Can Crash', 'trash can|garbage can|bin crash', .3, 6),
 ('Frying Pan Clang', 'frying pan|pan hit|pan clang|pan', .2, 4), ('Bass Drum Hit', 'bass drum', .2, 4), ('Floor Tom Hit', 'floor tom|tom drum|tom', .2, 4), ('Trunk Slam', 'trunk slam|car trunk|trunk', .2, 4),
 ('Sandbag Thud', 'sandbag|sand bag', .1, 3), ('Book Slam', 'book slam|book drop|book', .1, 4), ('Table Slam', 'table slam|table hit|table', .1, 4), ('Basketball Bounce', 'basketball', .3, 6),
 ('Karate Chop', 'karate chop|karate|chop', .1, 3), ('Hit Impact', 'hit impact|impact', .2, 4), ('Boulder Drop', 'boulder|rock drop', .3, 6), ('Wall Crash', 'wall crash|wall', .3, 6),
 ('Piano Slam', 'piano slam|piano crash|piano drop', .3, 6), ('Bell Clang', 'bell clang|bell hit', .3, 6), ('Chain Clank', 'chain', .2, 5), ('Crate Drop', 'crate|box drop|box', .2, 5),
])
a('whoosh', [
 ('Arm Swing', 'arm swing|arm whoosh|swing', .1, 2), ('Wind Whoosh', 'wind whoosh|whoosh wind|wind', .3, 4), ('Bamboo Swing', 'bamboo', .1, 3), ('Hand Swipe', 'hand swipe|swipe', .1, 3),
 ('Flag Flap', 'flag', .3, 6), ('Cloth Flutter', 'cloth|fabric|cape', .2, 5), ('Bicycle Pass', 'bicycle pass|bike pass|bicycle|bike', .5, 6), ('Plane Takeoff', 'plane takeoff|airplane|aeroplane|plane', 1, 9),
 ('Firework Whistle', 'firework whistle|fireworks|firework', .5, 8), ('Ball Throw', 'ball throw|throw', .1, 3), ('Rubber Band Snap', 'rubber band', .1, 3), ('Desk Fan Wind', 'fan', 1, 8),
 ('Zipline Slide', 'zipline|zip line', 1, 8), ('Skateboard Roll', 'skateboard', 1, 8), ('Speedboat Pass', 'speedboat|speed boat|boat pass|boat', 1, 8), ('Air Whoosh', 'air whoosh|whoosh air|air blast', .2, 4),
 ('Fast Whoosh Pass', 'fast whoosh|whoosh fast|whoosh', .2, 3), ('Swoosh Hit', 'swoosh hit|swoosh', .2, 3), ('Sweep Whoosh', 'whoosh sweep|sweep|swish', .2, 3), ('Broom Sweep', 'broom', .3, 5),
])
a('notify', [
 ('Temple Bell', 'temple bell|japanese bell|buddhist bell|bell', .5, 8), ('Alarm Clock Ring', 'alarm clock', .5, 6), ('Doorbell Chime', 'doorbell', .5, 6), ('Old Phone Ring', 'telephone ring|phone ring|old phone', .5, 6),
 ('Whistle Blow', 'whistle', .3, 4), ('Triangle Hit', 'triangle', .3, 6), ('Crystal Bowl Ring', 'crystal bowl|glass bowl|crystal', .5, 8), ('Music Box Note', 'music box', .3, 6),
 ('Glass Tap', 'glass tap|glass tink|tink', .1, 3), ('Chime Bar Hit', 'chime bar|chimes|chime', .3, 6), ('Cash Ding', 'cash ding|ding', .2, 3), ('Piano Chime', 'piano chime|piano', .3, 5),
])
a('pop', [
 ('Egg Crack', 'egg crack|egg', .1, 3), ('Paper Bag Pop', 'paper bag', .1, 3), ('Finger Pop', 'finger pop|pop', .05, 2), ('Water Balloon Burst', 'water balloon|balloon burst|balloon', .2, 4),
 ('Squeeze Squirt', 'squirt|squeeze', .1, 3), ('Bubbling Water', 'bubbling water|bubbles water|bubbling', .5, 6),
])
a('ui', [
 ('Key Press', 'key press|keypress|key', .05, 2), ('Push Button', 'push button|button', .05, 2), ('Toggle Switch', 'toggle switch|switch', .05, 2), ('Paper Crumple', 'paper crumple|crumple', .3, 5),
 ('Cardboard Box Open', 'cardboard', .3, 6), ('Coin Spin', 'coin spin|spinning coin', .5, 6), ('Pen Click', 'pen click|click pen', .05, 2),
])


# 25 highlights for the preview reel (names as published)
REEL = ['Funky Swoosh', 'Braam Hit', 'Short Riser', 'Orchestral Bass Drum Hit', 'Horror Sting', 'Glass Shatter', 'Metal Door Slam', 'Wood Smash', 'Kyoto Temple Bell', 'Tubular Bell',
        'Sleigh Bells', 'Bubbling Water', 'Soda Bottle Fizz', 'Wolf Whistle', 'Sneeze', 'Evil Laugh', 'Yeehaw', 'Slot Machine Payout', 'Treasure Chest Open', 'Spell Cast',
        'Dragon Roar', 'Item Sparkle', 'Rooster Crow', 'Duck Quack', 'Waterfall', 'Rope Swing', 'Alarm Clock', 'Cow Moo']
