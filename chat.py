from ui import *
import bisect
# timed replies in the order viewers see the show
replies="""HIII|THE RULER|how many millimeters|too late lol|angel descent!!|KANGELLLLL|BLESS|it's 2am here|my sleep schedule is gone|sound is fine|check your settings|lmaooo|lost and found??|my sleep!|my will to study|i lost an entire weekend|can u find my socks|my paycheck too|worth every penny|merch haul when|i accept this deal
WHAT FILE|open itttt|don't double click|one year exactly??|important lore|i'm scared now|not the old bios|i just cringed physically|no way|no comment|black cat gang|THE CROSSES|i had wings on mine|you didn't have to say that|do we have a deal|THREE|remember the promise|i have the clip ready
hi sea salt|summer servers :(|i miss my duo|2:13...|that hits|one year??|nooooo|lost tomorrow omg|i was NOT ready|same|same here|why is this so real|i still have them added|the little pop up...|typing...|don't log off yet|i do that too|ninja duo|LET'S HELP
VOTE VOTE|option one|pick 2 pls|her little smile lol|DUCK|QUACK|#3 obviously|100% duck|send it|why is 2 losing|justice for 2|one is too formal|duck sweep|QUACK QUACK|WE WON|what map was it|just one more round|good luck sea salt|privacy queen|ONE DOWN
what was THAT|my headphones|autoplay in 2026 lol|scared me too|hello barley tea|six seconds!!|siblings are funny|do the dance|play it again|wait that's catchy|boing|i moved too|FULL CAM|here we go|right left right|you're mirrored|clip this right now|my shoulders hurt|MICROWAVE
name it quackstep|the prize is priceless|rice anthem|fried rice nation|let her cook|i want pudding now|mine doesn't spin either|sister reveal??|HELLO SISTER|milk??|not one of us got it|we were so confident|she knew the song?!|no way|RINGTONE??|i'm crying|call your sister|two down|we need a full version
water break!|hydrate gang|brb|ok she's gone|we can hear u|MIC IS ON|check the cup|pen straw|SHE LIKES US|shhh don't tell her|we love you too|i heard NOTHING|ears open|who's gonna tell her|everything angel|NO CLIPS GUYS|already clipped|awwww|best night ever
front row!!|that name feels familiar|i miss prechat|replay gang|night shift here|the inside jokes fr|lurkers rise|there's always room|SHE REMEMBERS|that's so sweet|the dinner guy??|CURRY WEEK|i was there|day 8 was toast|udon counts right|shes got receipts|wait what|restart??|first time here
who is she|new here hii|i'm having toast|ramen|rice and eggs|pasta!!|she seems cool|wasting NO time|what are your intentions|rice cooker meta|five cups wow|WHERE|FRONT ROW!!|BEEF STEW|welcome home|welcome back!!!|we saved your seat|archive gang represent|three done|THE FILE
a promise is a promise|shhh|here we go|oh it's quiet|11:59|was that the frozen stream|i remember the crash|we waited|oh angel|handwritten...|can we see it|take your time|wait what|i'd find you|at the station|WHICH ONE|east exit|the one with the stairs
that's a good question|we meet here|i know the names|i see you all the time|microwave guy!!|THE LORE|congrats on the upgrade|on the moon|by the ice cream|the pink sky!!|DRAWING STREAM|draw a duck|a bench|station guy pls|that's a stapler|beautiful chair|i'm sitting already
pastel blue!!|stars please|pink light <3|what's in that machine|MILK|PLAY THE SONG|a duck!!|that's our guy|he's looking at me|he's so round|team four legs|NOTIF|SEA SALT IS BACK|omg update|TWO DUCKS|THEY BOTH SENT IT|check the clock|2:13!!!!|i need a minute|draw them together
add a sign|write welcome|save point!!|i love this place|see you tomorrow|perfect|ma ta a shi ta|ready!!|pose please|SAVED|new wallpaper|CHEESE|my eyes closed too|another one please|cute lol|found my new icon|if you see me say hi|i was here|we were here|save it angel
one more line?|go on|we're here|SAVE HER A SEAT|front row for you|chair chair chair|seat for angel|sit with us|right here!!|by the ducks|ALL FOUND|what about the earbud|NO WAY|it was there the whole time|get some sleep bro|thank you angel|good night!!|BLESS|BLESS|amen|see you tomorrow""".splitlines()
def events(tm):
 rng=random.Random(908)
 ev=[];sp={0:'pocky',6:'LeftEar',7:'LeftEar',12:'payday',13:'payday',22:'blackcat',36:'cloud',47:'duckman',49:'salted',50:'Mocha',72:'wattage',75:'fryrice',76:'lil_sis',77:'wattage',78:'BarleyTea',83:'BarleyTea',117:'sunrise',119:'sunrise',121:'FrontRow',139:'Station',140:'Station',145:'wattage',150:'Station',189:'LeftEar'}
 def add(t,m,n=None,tip=False):ev.append((t,(n or rng.choice(names),m,tip)))
 for j,s in enumerate('waiting|made it in time|anyone else up?|good evening chat|starting soon!!|angel check|hi from the night shift|i love this song|welcome back|here she comes!'.split('|')):add(-13+j*2.6,s)
 for k,(st,title,_) in enumerate(chap):
  t0=tm[st][0];end=tm[chap[k+1][0]][0] if k+1<len(chap) else 1181
  cc=replies[k].split('|')
  for i,s in enumerate(cc):add(t0+.74+(end-t0-2)*(i+.22*rng.random())/len(cc),s)
 for i,(c,n,e,j,en,msg) in enumerate(ls):
  start,end=tm[i]
  if msg:add(start-(3.3 if i==121 else rng.uniform(1.2,2.6)),msg.split(':')[-1],sp.get(i))
  pool={'l':'LMAO|lolol|HELP|www|pffft|HAHAHA|PLS|dying rn|this is so dumb lol','g':'WHAT|omg|??!|HUH|wait|NO WAY|!!!!!|ahhh|wait a second','a':'sorry angel|yes ma’am|SHE MAD|LOL|we got caught|my bad|scary...','t':'<3|awwww|;_;|i get it|that got me|oh...|angel...|<333|:' + "'"+')','b':'so cute|<3|she’s blushing|angel...|aww|;_;|too cute','w':'BLESS|<33|THE WINK|!!|kawaii|angel!!','h':'YAY|lets gooo|BLESS|yes!!|omg|cheering|yaaay|<3','d':'lol|real|the face|LMAO|fair enough|oof|www|oh nooo','s':'...|oh?|wait|:o|?!|um|oh|huh','p':'hehe|LOL|:3|classic|www|lmao|that smile|lol ok','r':'oh?|hmm|:O|reading chat|hello!|yes|!!|what|ooh','m':'right|hmm|same|true|:3|ohh|yep|i see|really?'}.get(e,'<3')
  if rng.random()<.87:add((start+end)/2+rng.uniform(-.1,1.2),rng.choice(pool.split('|')))
  if i in (4,13,26,47,56,73,84,98,109,124,142,156,166,175,186,192):add(start+.2,{4:'for the ruler',13:'buy another acrylic stand',26:'remember this promise',47:'duck campaign fund',56:'one more game!',73:'give my prize to the duck',84:'milk money',98:'for a new mute button',109:'curry fund',124:'hi from the replay!',142:'i know all your names',156:'one milk please',166:'for the second duck',175:'one more pic please',186:'reserved for you',192:'see you tomorrow!'}[i],tip=True)
 for j in range(10):add(tm[47][0]+1.3*j,rng.choice(['quack','3','DUCK','duck!!','33333']))
 for j in range(8):add(tm[184][0]-3+.61*j,rng.choice(['saved you a seat','chair!!','CHAIR','this seat is yours']))
 for j in range(9):add(1180+j*2,rng.choice(['BLESS','good night!','see you tomorrow','<3','bye angel','sweet dreams']))
 return sorted(ev)
