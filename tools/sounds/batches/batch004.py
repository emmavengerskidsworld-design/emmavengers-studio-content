"""Sound FX batch 004 (Thursday 2026-12-17): the slot list. Theme: creator essentials, take two - cinematic, impacts, whooshes, magic,
plus weapons / action, vehicles, footsteps and foley, and a few gaps in the other categories.
A slot is (final human name, category, search alternatives separated by '|', min seconds, max seconds, electronic_ok).
The search alternatives are Freesound text queries; a proposal only counts when EVERY word of the alternative that found it appears in its title.
Names must be new, human and unnumbered (tools/sfx_batch.py check enforces it). Every pick is reviewed by hand (batch004_review.json).
Run:  python3 tools/sfx_batch.py curate 004 && pick 004 --propose && (review) && pick 004 && screen 004 && process 004 && check 004 && publish 004
"""
BATCH = '004'
DATE = '2026-12-17'
S = []
def a(cat, rows):
    for r in rows: S.append((r[0], cat, r[1], r[2], r[3], (r[4] if len(r) > 4 else False)))

a('cinematic', [
 ('Bass Drop', 'bass drop', .5, 8), ('Sub Hit', 'sub hit|sub drop|sub boom', .4, 6), ('Braam Blast', 'braam', .8, 8), ('Reverse Crash', 'reverse crash|reverse cymbal crash', .8, 8),
 ('Long Riser', 'riser', 2, 12), ('Noise Riser', 'noise riser|white noise riser|riser noise', 1.5, 12), ('Downlifter', 'downlifter|downshifter|downsweep', .8, 8),
 ('Boom Tail', 'boom tail|boom reverb|deep boom', .8, 8), ('Epic Drum Hit', 'epic drum|epic hit|drum hit', .4, 6), ('Orchestra Stab Hit', 'orchestra stab|orchestral stab', .4, 6),
 ('Cymbal Crash Hit', 'cymbal crash|crash cymbal', .8, 8), ('War Drum Hit', 'war drum', .3, 5), ('Gong Hit', 'gong hit|gong', .8, 8), ('Choir Hit', 'choir hit|choir stab', .5, 6),
 ('Horn Call', 'horn call|hunting horn|bugle call', .8, 8), ('String Swell', 'string swell|strings swell', 1.5, 10), ('Piano Sting', 'piano sting|piano hit', .4, 6),
 ('Glitch Intro', 'glitch intro|glitch', .3, 4), ('Heartbeat Slow', 'heartbeat', 1, 8), ('Tension Drone', 'tension drone|drone tension|dark drone', 2, 14),
 ('Tape Stop', 'tape stop', .3, 4), ('Power Down Sweep', 'power down', .4, 5), ('Vinyl Rewind', 'vinyl rewind|record rewind|vinyl spinback', .4, 4),
 ('Distant Thunder', 'distant thunder|thunder rumble|thunder distant', 1.5, 14), ('Suspense Pulse', 'suspense|pulse suspense', 1, 10), ('Dark Ambient Hit', 'dark hit|dark impact|horror hit', .5, 7),
 ('Reverse Piano', 'reverse piano', .8, 8), ('Cello Swell', 'cello', 1, 9), ('Pipe Organ Chord', 'pipe organ', 1, 9), ('Sword Clash', 'sword clash|swords clash', .3, 4),
 ('Metal Hit Reverb', 'metal hit reverb|metal impact reverb', .5, 7), ('Build Up Rise', 'build up|buildup', 1.5, 12), ('Doom Bell', 'doom bell|dark bell', 1, 10),
 ('Trailer Whoosh Hit', 'whoosh hit|hit whoosh', .5, 6), ('Reverse Hit', 'reverse hit|reverse impact', .5, 6), ('Stinger Hit', 'stinger', .4, 6),
 ('Cinematic Hit', 'cinematic hit|cinematic impact', .4, 7), ('Deep Ambient Rumble', 'rumble', 1.5, 12), ('Earthquake Rumble', 'earthquake', 2, 14),
 ('Lightning Strike', 'lightning strike|lightning', .5, 8), ('Clock Ticking Tension', 'clock ticking|ticking clock', 1.5, 10), ('Wind Up Release', 'wind up', .5, 6),
 ('Bass Drum Boom', 'bass drum', .3, 5), ('Snare Hit Cinematic', 'snare hit', .2, 4), ('Gong Crash', 'gong crash', 1, 10),
])
a('impact', [
 ('Door Slam', 'door slam|slam door|door slamming', .3, 4), ('Heavy Thud', 'thud', .2, 3), ('Wood Crack', 'wood crack|wood break|wood snap', .2, 4), ('Glass Break', 'glass break|breaking glass', .3, 5),
 ('Metal Clang', 'metal clang|clang', .2, 4), ('Bowling Strike', 'bowling', .8, 7), ('Hammer Hit', 'hammer hit|hammer', .2, 3), ('Watermelon Smash', 'watermelon', .2, 4),
 ('Baseball Bat Hit', 'baseball hit|bat hit|baseball bat', .2, 3), ('Pillow Thump', 'pillow', .2, 3), ('Cannon Shot', 'cannon shot|cannon fire|cannon', .5, 7), ('Gate Slam', 'gate slam|gate close', .3, 4),
 ('Kick Drum Thump', 'kick drum', .2, 3), ('Body Fall', 'body fall|body drop|falling body', .4, 5), ('Punch Impact', 'punch', .2, 3), ('Slap', 'slap', .1, 2), ('Kick Impact', 'kick hit|kick impact', .2, 3),
 ('Snare Hit', 'snare', .2, 3), ('Tom Hit', 'tom hit|tom drum', .2, 3), ('Basketball Bounce', 'basketball bounce|basketball dribble', .3, 5), ('Tennis Ball Hit', 'tennis', .1, 3),
 ('Golf Ball Hit', 'golf hit|golf ball hit|golf club hit', .1, 3), ('Car Door Close', 'car door', .3, 4), ('Chest Lid Close', 'chest close|chest lid|box lid', .3, 4),
 ('Hammer on Nail', 'hammer nail|nail hammer', .2, 3), ('Bin Lid Bang', 'bin lid|trash can lid', .2, 4), ('Pot Clang', 'pot lid|pot clang|cooking pot', .2, 4), ('Cymbal Choke', 'cymbal choke|choked cymbal', .2, 3),
 ('Book Drop', 'book drop|book fall', .2, 3), ('Sandbag Drop', 'sandbag', .2, 3), ('Metal Slam', 'metal slam', .2, 4), ('Wood Slam', 'wood slam', .2, 4), ('Concrete Smash', 'concrete', .2, 4),
 ('Punching Bag Hit', 'punching bag', .2, 3), ('Brick Drop', 'brick', .2, 4), ('Plate Smash', 'plate smash|plate break|plate crash', .3, 5), ('Frying Pan Clang', 'frying pan', .2, 4),
 ('Trunk Slam', 'trunk slam', .3, 4), ('Book Slam', 'book slam', .2, 3), ('Table Hit', 'table hit|table knock', .1, 3), ('Punching Impact Heavy', 'heavy punch', .2, 3),
 ('Boulder Drop', 'boulder', .4, 6), ('Wall Crash', 'wall crash|crash wall', .4, 6), ('Bell Clang', 'bell clang', .3, 5), ('Crate Drop', 'crate', .2, 4), ('Hit Impact', 'hit impact|impact hit', .2, 4),
 ('Headbutt', 'headbutt', .2, 3), ('Bottle Break', 'bottle break|bottle smash|breaking bottle', .3, 5), ('Window Break', 'window break|window smash', .3, 5), ('Chair Fall', 'chair fall|chair drop', .3, 4),
 ('Stomp', 'stomp', .1, 2), ('Knock on Wood', 'knock wood|wood knock|knocking wood', .1, 3), ('Coconut Crack', 'coconut', .2, 3), ('Axe Chop Wood', 'axe chop|axe wood|chopping wood', .2, 4),
 ('Anvil Hammer', 'anvil hammer|blacksmith', .3, 5), ('Metal Sheet Bang', 'metal sheet', .3, 5), ('Cardboard Box Drop', 'box drop|cardboard drop', .2, 3), ('Snowball Hit', 'snowball', .2, 3),
])
a('whoosh', [
 ('Fast Whoosh Pass', 'fast whoosh|quick whoosh', .2, 2.5), ('Slow Whoosh', 'slow whoosh', .6, 4), ('Deep Whoosh Pass', 'deep whoosh', .4, 4), ('Airy Whoosh', 'airy whoosh|air whoosh', .3, 3),
 ('Metal Whoosh', 'metal whoosh|metal swoosh', .3, 3), ('Cloth Whoosh', 'cloth whoosh|fabric whoosh|cloth swoosh', .2, 3), ('Wind Whoosh', 'wind whoosh', .3, 4), ('Sword Swing', 'sword swing|sword swoosh', .2, 3),
 ('Staff Swing', 'staff swing|staff whoosh', .2, 3), ('Arrow Flyby', 'arrow flyby|arrow whoosh|arrow fly', .2, 3), ('Bird Flyby', 'bird flyby|bird wings|wings flapping', .3, 4),
 ('Jet Flyby', 'jet flyby|jet pass|jet fly', 1, 10), ('Drone Flyby', 'drone flyby|drone fly|quadcopter', 1, 10), ('Car Pass By', 'car pass|car passing|car flyby', 1, 8),
 ('Bicycle Pass', 'bicycle pass|bike pass|bicycle passing', 1, 8), ('Ball Throw', 'ball throw|throw ball', .2, 3), ('Speed Lines Zip', 'zip|zipping', .1, 2), ('Page Turn', 'page turn|turning page', .2, 3),
 ('Swipe Transition', 'swipe', .1, 2), ('Glitch Transition', 'glitch transition|glitch whoosh', .2, 3), ('Boomerang Whoosh', 'boomerang', .3, 4), ('Frisbee Whoosh', 'frisbee', .2, 4),
 ('Jump Rope Swish', 'jump rope|skipping rope', .3, 5), ('Towel Whip', 'towel whip|towel snap', .2, 3), ('Arm Swing', 'arm swing|arm whoosh', .2, 3), ('Bamboo Swing', 'bamboo swing|bamboo whoosh', .2, 3),
 ('Plane Flyover', 'plane flyover|airplane flyover|plane fly', 2, 14), ('Train Pass', 'train pass|train passing', 1, 10), ('Speedboat Pass', 'speedboat|boat pass', 1, 10),
 ('Skateboard Roll By', 'skateboard', 1, 8), ('Zipline Slide', 'zipline|zip line', 1, 8), ('Rubber Band Snap', 'rubber band', .1, 2), ('Bat Swoosh', 'bat swoosh|bat swing', .2, 3),
 ('Sweep Transition', 'sweep', .3, 4), ('Swoosh Transition', 'swoosh', .2, 3), ('Flag Wave Whoosh', 'flag', .3, 4), ('Cape Whoosh', 'cape', .2, 3), ('Whip Whoosh', 'whip whoosh|whip', .2, 3),
 ('Knife Swing', 'knife swing|knife swoosh', .2, 3), ('Axe Swing', 'axe swing|axe whoosh', .2, 3), ('Katana Slash', 'katana', .2, 3), ('Helicopter Flyover', 'helicopter', 2, 14),
])
a('magic', [
 ('Harp Glissando Up', 'harp glissando|glissando harp', .8, 6), ('Chime Rise', 'chimes up|chime up|rising chimes', .5, 5), ('Sparkle Burst', 'sparkle burst|sparkle', .4, 5),
 ('Fairy Dust', 'fairy dust|fairy', .5, 5), ('Spell Charge', 'spell charge|charging spell|magic charge', .5, 6), ('Magic Spell', 'magic spell|spell', .4, 5), ('Portal Open', 'portal', .5, 6),
 ('Wand Zap', 'wand', .2, 4), ('Crystal Ring', 'crystal', .4, 5), ('Potion Fizz', 'potion', .4, 5), ('Shimmer Pad', 'shimmer', .8, 6), ('Treasure Reveal', 'treasure', .5, 6),
 ('Level Up Shimmer', 'level up', .4, 5), ('Transformation', 'transformation|transform', .5, 6), ('Magic Twinkle', 'twinkle', .3, 5), ('Magic Bells', 'magic bells|magical bells', .5, 6),
 ('Enchanted Chimes', 'enchanted', .5, 6), ('Magic Dust Sprinkle', 'magic dust', .4, 5), ('Spell Fail', 'spell fail|magic fail', .3, 4), ('Wizard Spell', 'wizard', .4, 5),
 ('Fairy Wings', 'fairy wings', .4, 5), ('Magic Poof', 'magic poof|poof', .2, 3), ('Genie Appear', 'genie', .4, 5), ('Magical Reveal', 'magical reveal|magic reveal', .5, 6),
 ('Crystal Charge', 'crystal charge', .5, 6), ('Star Sparkle', 'star sparkle|stars sparkle', .3, 5),
])
a('impact', [
 ('Gunshot', 'gunshot|gun shot', .2, 4), ('Pistol Shot', 'pistol', .2, 4), ('Rifle Shot', 'rifle', .2, 5), ('Shotgun Blast', 'shotgun', .2, 5), ('Machine Gun Burst', 'machine gun', .4, 5),
 ('Bullet Ricochet', 'ricochet', .3, 4), ('Bullet Casing Drop', 'shell casing|bullet casing|casing drop', .2, 3), ('Gun Reload', 'gun reload|reload gun|reloading', .3, 4), ('Gun Cocking', 'gun cock|cocking', .2, 3),
 ('Arrow Hit Target', 'arrow hit|arrow impact', .2, 3), ('Sword Hit', 'sword hit|sword impact', .2, 3), ('Sword Draw', 'sword draw', .3, 3), ('Explosion Boom', 'explosion', .5, 7),
 ('Firecracker Pop', 'firecracker', .2, 4), ('Firework Burst', 'firework', .5, 7),
])
a('whoosh', [
 ('Bullet Whizz By', 'bullet whiz|bullet whizz|bullet pass', .2, 3), ('Arrow Release', 'arrow release|bow release|bow shot|arrow shot', .2, 3),
])
a('ui', [
 ('Footsteps on Wood', 'footsteps wood|footsteps wooden|wooden floor footsteps', .5, 6), ('Footsteps on Gravel', 'footsteps gravel', .5, 6), ('Footsteps in Snow', 'footsteps snow', .5, 6),
 ('Footsteps on Tile', 'footsteps tile|footsteps tiles', .5, 6), ('High Heels Footsteps', 'high heels', .5, 6), ('Running Footsteps', 'running footsteps|running', .5, 6),
 ('Door Open Creak', 'door open|opening door', .4, 5), ('Door Close', 'door close|door closing|closing door', .3, 4), ('Door Lock', 'door lock|lock door', .2, 3), ('Keys Jingle', 'keys jingle|jingling keys|keys', .3, 4),
 ('Light Switch', 'light switch', .1, 2), ('Drawer Open', 'drawer open|opening drawer', .3, 4), ('Cabinet Close', 'cabinet', .2, 3), ('Window Open', 'window open|opening window', .3, 4),
 ('Chair Squeak', 'chair', .3, 4), ('Book Page Flip', 'page flip|book page', .2, 3), ('Pen Writing', 'pen writing|writing pen', .5, 5), ('Marker on Whiteboard', 'whiteboard|marker', .5, 5),
 ('Coin Drop', 'coin drop|dropping coin', .2, 3), ('Cash Register Drawer', 'cash register|till', .3, 4), ('Umbrella Close', 'umbrella close|closing umbrella', .2, 3), ('Suitcase Zip', 'suitcase', .4, 5),
 ('Backpack Zip', 'backpack', .3, 4), ('Phone Pickup', 'phone pickup|pick up phone|phone receiver', .2, 3), ('Phone Hang Up', 'hang up|hangup', .2, 3), ('Glass Set Down', 'glass table|glass down|putting glass', .2, 3),
 ('Cup on Saucer', 'saucer|cup', .2, 3), ('Cutlery Clink', 'cutlery|fork', .2, 3), ('Water Pour', 'pouring water|water pour', 1, 6), ('Kettle Whistle', 'kettle', 1, 7),
])
a('pop', [
 ('Bottle Cap Twist', 'bottle cap|cap twist', .2, 3), ('Can Tab Open', 'can tab|tab open|soda can open', .2, 3), ('Bubble Wrap Pop', 'bubble wrap', .3, 5), ('Egg Crack', 'egg crack|cracking egg', .2, 3),
 ('Finger Snap', 'finger snap|snap fingers', .1, 2), ('Knuckle Crack', 'knuckle', .1, 2), ('Chewing Crunch', 'chewing|crunch', .3, 4), ('Chips Crunch', 'chips crunch|crisps', .2, 3),
 ('Water Splash', 'water splash|splash', .3, 5), ('Jump in Water', 'jump water|water jump', .4, 5),
])
a('notify', [
 ('Desk Bell', 'desk bell|service bell|reception bell', .3, 5), ('Doorbell Classic', 'doorbell', .5, 5), ('Chime Bar', 'chime bar|chime', .4, 5), ('Triangle Ring', 'triangle', .4, 6),
 ('Cowbell Hit', 'cowbell', .2, 4), ('Tuning Fork', 'tuning fork', .5, 7), ('Harp Pluck', 'harp pluck|harp note', .3, 5), ('Music Box Note', 'music box', .5, 6), ('Wind Chimes', 'wind chimes|wind chime', 1, 7),
 ('Church Bell', 'church bell', 1, 8), ('Dinner Bell', 'dinner bell', .5, 6), ('Bell Ring', 'bell ring|ringing bell', .4, 6),
])
a('cartoon', [
 ('Boing Spring', 'boing', .2, 3), ('Slide Whistle Fall', 'slide whistle', .3, 4), ('Zip Away', 'zip away|cartoon zip', .2, 2), ('Cartoon Bonk', 'bonk', .1, 2), ('Clown Horn', 'clown horn|clown', .2, 3),
 ('Squeak Cartoon', 'squeak', .1, 2), ('Baby Rattle', 'rattle', .2, 4), ('Toy Drum', 'toy drum', .2, 4), ('Toy Trumpet', 'toy trumpet', .3, 4), ('Toy Xylophone', 'toy xylophone', .3, 5),
 ('Balloon Inflate', 'balloon inflate|inflating balloon|blow balloon', .5, 6), ('Marble Run', 'marble', .4, 6), ('Dominoes Falling', 'dominoes|dominos', .5, 6), ('Building Blocks', 'building blocks|lego', .3, 5),
 ('Cartoon Run', 'cartoon run|running cartoon', .3, 4), ('Cartoon Fall', 'cartoon fall|falling whistle', .4, 4),
])
a('comedy', [
 ('Crowd Gasp', 'crowd gasp|gasp crowd|audience gasp', .4, 4), ('Crowd Laugh', 'crowd laugh|audience laughter|crowd laughing', .8, 7), ('Crowd Applause', 'applause|clapping', 1, 8),
 ('Sad Trombone Wah', 'sad trombone|trombone sad|wah wah', 1, 6), ('Crowd Whistle', 'crowd whistle|whistling crowd|audience whistle', .5, 5), ('Rim Shot Joke', 'rimshot|rim shot|ba dum tss', .4, 4),
 ('Crowd Cheer Yay', 'crowd cheer|cheering crowd', .8, 7), ('Cricket Chirp Awkward', 'cricket', .5, 5), ('Boing Comedy', 'comedy boing', .2, 3),
])
a('game', [
 ('Coin Pickup', 'coin pickup|coin collect|pickup coin', .2, 3), ('Power Up Chime', 'power up|powerup', .3, 4), ('Victory Jingle Short', 'victory', .5, 6), ('Game Over Sound', 'game over', .5, 6),
 ('Controller Button', 'controller button|gamepad|button press game', .1, 2), ('Card Flip', 'card flip|flip card|playing card', .1, 2), ('Dice Shake', 'dice shake|shaking dice', .4, 4),
 ('Pinball Flipper', 'pinball', .2, 4), ('Jackpot Coins', 'jackpot', .5, 6), ('Slot Machine Lever', 'slot machine', .3, 5), ('Casino Chips', 'casino chips|poker chips', .3, 4),
 ('Board Game Piece', 'board game|game piece', .1, 2), ('Key Unlock', 'key unlock|unlock|unlocking', .2, 3), ('Arcade Button', 'arcade button|arcade', .1, 2),
])
a('animals', [
 ('Horse Gallop', 'horse gallop|galloping|gallop', 1, 8), ('Cat Hiss', 'cat hiss|hissing cat', .3, 4), ('Dog Growl', 'dog growl|growling dog', .4, 5), ('Lion Roar', 'lion roar|lion', .8, 7),
 ('Elephant Trumpet', 'elephant', .8, 7), ('Monkey Chatter', 'monkey', .5, 6), ('Wolf Howl', 'wolf howl|howling wolf|wolf', 1, 8), ('Owl Hoot', 'owl', .4, 5), ('Hen Cluck', 'hen|cluck', .3, 4),
 ('Donkey Bray', 'donkey', .5, 6), ('Mouse Squeak', 'mouse squeak', .1, 2), ('Pigeon Coo', 'pigeon', .5, 5), ('Snake Hiss', 'snake hiss|snake', .4, 5), ('Cricket Chirps', 'crickets', 1, 8),
 ('Horse Snort', 'horse snort|snort', .3, 3), ('Dog Whimper', 'whimper|dog whine', .3, 4), ('Cat Meowing Twice', 'cat meow', .3, 4), ('Bird Chirp', 'bird chirp|chirping bird', .3, 5),
])
a('ambience', [
 ('Forest Ambience', 'forest', 5, 60), ('Jungle Ambience', 'jungle', 5, 60), ('River Stream', 'river|stream', 5, 60), ('Ocean Waves Shore', 'ocean waves|sea waves', 5, 60),
 ('Campfire Night', 'campfire|camp fire', 5, 60), ('Rain on Window', 'rain window|rain on window', 5, 60), ('Wind in Trees', 'wind trees|wind in trees', 5, 60), ('Restaurant Chatter', 'restaurant', 5, 60),
 ('Train Interior', 'train interior|inside train|train ride', 5, 60), ('Airport Terminal', 'airport', 5, 60), ('Kitchen Cooking', 'kitchen', 5, 60), ('Office Ambience', 'office', 5, 60),
 ('Night Ambience', 'night ambience|night ambience crickets', 5, 60), ('Birds Morning', 'morning birds|birds morning|dawn chorus', 5, 60), ('Crowd Stadium', 'stadium|crowd stadium', 5, 60),
])
REEL = []
