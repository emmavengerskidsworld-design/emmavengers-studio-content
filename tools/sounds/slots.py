# (name, category, query, dmin, dmax, allow_electronic)
S=[]
def a(cat,rows):
    for r in rows: S.append((r[0],cat,r[1],r[2],r[3],(r[4] if len(r)>4 else False)))
a('whoosh',[('Heavy Whoosh','heavy whoosh',.3,3),('Light Swoosh','light swoosh',.2,3),('Metallic Swipe','metal swipe',.2,3),('Wind Rush','wind gust',.5,5),
 ('Paper Flip','paper flip',.2,3),('Cloth Whip','cloth whoosh',.2,3),('Digital Glitch','glitch',.2,3,True),('Spin Whoosh','spin whoosh',.3,4),
 ('Sword Swish','sword swing',.2,2),('Stick Swish','stick swing',.2,2),('Arrow Fly By','arrow',.2,3),('Car Pass By','car pass by',1,6),
 ('Whip Crack','whip crack',.2,3),('Fabric Flap','fabric flap',.2,3),('Book Close','book close',.2,3),('Card Slide','card slide',.2,3),
 ('Sliding Door','sliding door',.5,5),('Wings Flap','wings flap',.3,4),('Air Puff','air puff',.1,2),('Jet Fly By','jet flyby',1,8)])
a('cinematic',[('Sub Drop','sub drop',.5,6,True),('Deep Thud','deep thud',.3,4),('Orchestra Hit','orchestra hit',.3,5),('Tension Riser','tension riser',1,8),
 ('Cymbal Swell','cymbal swell',1,8),('Dramatic Gong','gong hit',.5,8),('Horn Blast','horn blast',.5,5),('Trailer Hit','trailer hit',.5,8),
 ('Reveal Shimmer','shimmer',.5,6),('Victory Fanfare','victory fanfare',.5,7),('Big Bass Drum','bass drum hit',.3,5),('Thunder Clap','thunder clap',.5,8),
 ('Metal Impact','metal impact',.3,5),('Low Boom','low boom',.5,8),('Church Bell Toll','church bell',1,8),('Taiko Drum','taiko',.3,5),
 ('Heartbeat','heartbeat',.5,6),('Dramatic Piano Chord','piano chord',.5,6),('Choir Swell','choir',1,8),('Brass Stab','brass stab',.3,4)])
a('notify',[('Crystal Bell','crystal bell',.3,5),('Glass Ding','glass ding',.2,4),('Marimba Chime','marimba',.2,3),('Xylophone Alert','xylophone',.2,3),
 ('Desk Bell','desk bell',.2,4),('Subtle Ping','ping',.1,2,True),('Bright Notify','notification bright',.2,3,True),('Double Chime','double chime',.3,4),
 ('Wooden Chime','wood chime',.3,5),('Level Up Chime','level up',.3,4),('Bicycle Bell','bicycle bell',.2,4),('Hand Bell','hand bell',.3,4),
 ('Triangle Ding','triangle instrument',.3,5),('Music Box Note','music box',.3,5),('Glockenspiel Ding','glockenspiel',.2,4),('Glass Clink','glass clink',.1,3),
 ('Kalimba Note','kalimba',.2,4),('Singing Bowl','singing bowl',1,8),('Elevator Ding','elevator ding',.3,4),('Phone Vibrate','phone vibration',.3,3),('School Bell','school bell',.5,6)])
a('pop',[('Soft Pop','soft pop',.05,1.5),('Mouth Pop','mouth pop',.05,1.5),('Water Droplet','water drop',.1,2),('Uncork','uncork',.2,2),
 ('Finger Snap','finger snap',.05,1.5),('Double Bubble','bubble',.1,2),('Fizz Pour','fizz',.5,5),('Bubble Wrap','bubble wrap',.2,3),
 ('Popcorn Pop','popcorn',.3,4),('Lid Pop','lid pop',.1,2),('Water Plop','plop',.1,2),('Water Bloop','bloop',.1,2),
 ('Can Open','can open',.2,3),('Suction Pop','suction',.1,2),('Toy Pop Gun','pop gun',.1,2),('Small Splash','splash',.2,3)])
a('cartoon',[('Bouncy Spring','spring boing',.2,3),('Comic Bonk','bonk',.1,2),('Cartoon Slip','slip',.3,3),('Funny Honk','clown horn',.2,3),
 ('Kazoo','kazoo',.3,4),('Magic Wand','magic wand',.3,4),('Fairy Dust','fairy',.3,5),('Kids Laugh','kids laugh',.5,6),
 ('Party Horn','party horn',.3,3),('Xylophone Run','xylophone glissando',.3,4),('Rubber Duck Squeak','rubber duck',.1,2),('Cartoon Run','cartoon run',.3,4),
 ('Tiptoe Steps','tiptoe',.5,5),('Cartoon Splat','splat',.1,2),('Wobble','wobble',.3,3),('Toy Whistle','toy whistle',.2,3),
 ('Baby Giggle','baby laugh',.5,5),('Jaw Harp Twang','jaw harp',.3,4),('Zip Away','zip',.1,2),('Kids Wow','wow kids',.3,3)])
a('comedy',[('Small Clap','clap small',.3,4),('Big Crowd Cheer','crowd cheer',1,8),('Snare Roll','snare roll',1,6),('Cymbal Crash','crash cymbal',.5,5),
 ('Vinyl Scratch','vinyl scratch',.2,3),('Surprised Gasp','surprised',.2,3),('Crowd Boo','boo',.5,6),('Dun Dun Dun','dun dun',.5,6),
 ('Chuckle','chuckle',.3,4),('Audience Laugh','audience laughter',1,8),('Golf Clap','golf clap',1,6),('Crowd Whistle','whistle crowd',.5,6),
 ('Crowd Ooh','ooh crowd',.5,5),('Crowd Aww','aww',.5,5),('Slow Clap','slow clap',1,8),('Cowbell','cowbell',.2,3),('Snore','snore',1,6),('Hmm Thinking','hmm',.3,3)])
a('ui',[('Mechanical Click','mechanical click',.05,1),('Soft Tap','tap',.05,1),('Camera Focus Beep','camera focus',.1,2,True),('Shutter Burst','shutter burst',.3,3),
 ('Typewriter Keys','typewriter typing',1,6),('Coin Clink','coin clink',.1,2),('Switch Flip','light switch',.05,1.5),('Countdown Beep','countdown',.5,6,True),
 ('Error Buzz','error',.2,2,True),('Success Chime','success',.3,3),('Keyboard Typing','keyboard typing',1,6),('Pen Click','pen click',.05,1.5),
 ('Stapler','stapler',.1,2),('Scissors Snip','scissors',.1,2),('Zipper','zipper',.3,3),('Door Knock','knock',.3,3),('Pencil Writing','pencil writing',1,6),('Toggle Click','toggle',.05,1)])
a('ambience',[('Gentle Creek','creek',6,180),('Morning Birds','morning birds',6,180),('City Cafe','cafe',6,180),('Fireplace Crackle','fireplace',6,180),
 ('Soft Wind','wind soft',6,180),('Classroom Murmur','classroom',6,180),('Night Crickets','night crickets',6,180),('Summer Park','park',6,180),
 ('Heavy Rain','heavy rain',6,180),('Beach Shore','beach waves',6,180),('Jungle','jungle',6,180),('Farm Morning','farm',6,180),('Thunderstorm','thunderstorm',6,180)])
