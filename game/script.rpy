define m = Character('Me', color="#C0C0C0")
define o = Character('Orange', color="#F08000")
define p = Character('Pepper', color="#D62828")
define w = Character('Watermelon', color="#FF7096")
define k = Character('Kiwi', color="#8DB600")
define s = Character('Scallion', color="#C8E6A0")
define st = Character('Strawberry', color="#FF4D6D")

default anger = 1
default clubsjoined = 0
default joinedclubs = []
default visitedclubs = []

init python:

    ragemin = 1
    ragemax = 11

    ragesprites = [
        "rageclock1rage",
        "rageclock2rage",
        "rageclock3rage",
        "rageclock4rage",
        "rageclock5rage",
        "rageclock6rage",
        "rageclock7rage",
        "rageclock8rage",
        "rageclock9rage",
        "rageclock10rage",
        "rageclock11rage",
    ]

    def grrchange(amount):
        global anger
        anger = max(ragemin, min(anger + amount, ragemax))

    def ragesprite():
        level = max(ragemin, min(anger, ragemax))
        return ragesprites[level - 1]

    def joinclub(name):
        global clubsjoined
        if name not in joinedclubs:
            joinedclubs.append(name)
            clubsjoined += 1

transform mawile(jaw):
    nearest True
    zoom jaw

transform budew(x, y):
    xpos x
    ypos y

transform ragepos:
    nearest True
    zoom 1.0
    anchor (0.0, 0.0)
    pos (20, 20)

transform badgepop(size=1.0):
    nearest True
    align (0.5, 0.4)
    alpha 0.0
    zoom 0.0
    easein 0.35 alpha 1.0 zoom (size * 1.2)
    ease 0.15 zoom size

screen ragebar():
    zorder 100
    add ragesprite() at ragepos


label start:

    scene blackscreen at mawile(10)


    m "Three years... three years had passed since the very first day I was confined within the dark, damp walls of that hospital."
    "Three whole years... The taste of those small white pills, pressed into my palms as if I were a lab rat, still lingers fresh on the tip of my tongue."
    "For a full year, in rooms where I couldn't even hear the echo of my own voice, I fought against the absurdity they called a nervous disorder."
    "My hatred did not erupt as a scream. Instead, everything,years of swallowed words, silenced protests, and overlooked resentments, was forcibly driven deep inside me, forbidden to rise like a heavy, scorching flood."
    "Despite everything, that old label of \"patient\" had been lifted from me. Really, though, the only outburst of rage I had over the past three years happened in the first few weeks after I entered that house of cold walls and endless breaths."
    "..."
    "Twelve."
    "..."
    "That was how old I was when I went through the ordeal that handed me a lifetime of torment in a single year."
    " Friendship was never anything more to me than a word. A fifteen year old without a single friend, a tiny kid hiding behind walls I had built myself."
    "A loser..."
    "..."
    "A loser, that is what I was."
    "..."
    "A Loser"
    "Yes, maybe everyone pulled away from me, yet if I had not refused to search for the keys to the door I had locked from the inside with silence and cowardice, would it really have turned out like this?"
    "No... NO. I will not let this cage decide who I am today. I will break this cycle."
    "And I will start with today. Today, everything will be different."

    pause 1.5


    "Later that day..."
    m "I guess trying to join some school clubs will be the best way to socialize."
    m "..."
    m "But what club should i join?"
    m "..."
    m "You know what, I will try to join them all."
    m "Who should i try to join first?"

    jump clubhub


label clubhub:


    if len(visitedclubs) >= 5:
        jump gameend

    menu:
        "Literature Club" if "literature" not in visitedclubs:
            $ visitedclubs.append("literature")
            show screen ragebar
            jump literr

        "Sports Club" if "sports" not in visitedclubs:
            $ visitedclubs.append("sports")
            show screen ragebar
            jump sportsclub

        "Maths Club" if "math" not in visitedclubs:
            $ visitedclubs.append("math")
            show screen ragebar
            jump mathclub

        "Photography Club" if "photography" not in visitedclubs:
            $ visitedclubs.append("photography")
            show screen ragebar
            jump photographyclub

        "Science Club" if "science" not in visitedclubs:
            $ visitedclubs.append("science")
            show screen ragebar
            jump scienceclub


label literr:

    scene classliterature at mawile(2)
    with dissolve
    play music edebimusic

    "..."
    m "I just hope literature stuff isn't boring."
    m "I CAN'T stand being bored."


    show orange at mawile(3.5), budew(320, 170)
    with dissolve

    o "Oh, a new face! Look at how the afternoon sun hits the dust motes... isn't it magical?"
    m "I... guess?"
    o "That's what I thought."
    o "Every single speck looks like a tiny star falling onto the pages!"
    o "Tell me, what kind of stories make your heart beat faster?"

    menu:
        "The ones where the main character finally learns to breathe without counting the seconds.":
            $ grrchange(-1)
            play sound clock_click
            "Nice!"

        "I've spent more time reading the spaces between the lines than the actual words.":
            o "On god I have no idea what that means but I liked the way you speak. It is unpredictable and..."
            o "{i}Poetic!!{/i}"
            o "Just as my favourite writer M. Souzén!!"

        "A good story doesn't need to pretend the ceiling isn't leaking just to keep the pages dry.":
            $ grrchange(1)
            play sound clock_click
            o "*starts crying drammatically* THAT'S VERY LITERARY!"
            m "Are you ok?"

        "The ones with... I dunno... kissin and stuff?":
            o "{size=-5}{i}Predictable to be honest.{/i}{/size}"

    if anger >= ragemax:
        jump gameover

    o "Anyways, why are you here? Don't you prefer sleeping all day like a stuffed bear with diffidence?"

    o "But don't get me wrong, being like that is also trully acceptable and (maybe) fun! However I still don't get why would you want to come here, literature club, of all places."

    menu:
        "I just wanted to socialize. Is it wrong?":
            $ grrchange(1)
            play sound clock_click
            o "O-Of course no! I were just being curious. I didn't mean to offend you."

        "What Do You Mean ?????":
            $ grrchange(3)
            play sound clock_click
            o "Apologies!"
            o "Forget what I said please."
            m "You are mean."
            o "I am trully sorry please pardon my fatuity!"
            m "Nevermind"

        "I wanted to see you.":
            o "*Gasps* Really?!"
            m "Yes. I just wanted to see you, talk with you and maybe learn something new."
            $ grrchange(-2)
            play sound clock_click

    if anger >= ragemax:
        jump gameover

    o "..."
    m "Why are you so silent?"
    o "I was just thinking about telling more about the world to you."
    m "I don't need that?"
    o "Yes you do."
    m "Ok then tell me."
    o "Good!"
    o "You know, even the darkest tragedies in this room end with a hidden blessing."
    o "Just like the rest of the world!"
    o "I truly believe sadness is just happiness waiting to bloom!"
    o "Don't you agree?"

    menu:
        "You are telling me this to me? How can I be remotely happy if all I've ever seen is hospital rooms and anger.":
            $ grrchange(5)
            play sound clock_click
            o "Hospital rooms? Oh! Then you already know how wonderful it feels when they finally open the window!"
            o "And anger is just passion that hasn't found its poem yet!"
            m "That's... not how any of this works."

        "Yes.":
            o "Good"

    if anger >= ragemax:
        jump gameover

    o "*pulls a battered book from the shelf and hugs it* Do you know Pollyanna? It's my favourite book in the whole universe!"
    o "The girl in it plays a game. Whatever happens, she has to find something to be glad about."
    o "I play it every single day! Watch: my pen leaked all over my homework... and now it looks like modern art!"
    m "(Oh no. She has a game.)"
    o "Your turn! What's one thing you're glad about today?"

    menu:
        "I guess... I'm glad I actually walked through that door today.":
            $ grrchange(-1)
            play sound clock_click
            o "*gasps* That is the most perspicacious answer anyone has ever given me! I'm writing it down!"

        "The dust stars, I suppose. You kind of ruined regular dust for me.":
            o "Ruined it into something magical! You're welcome!"

        "I'm glad the bell rings in forty minutes.":
            $ grrchange(1)
            play sound clock_click
            o "See? You're a natural! Something to look forward to is still a glad thing!"

        "Some days there is nothing to be glad about. Not everything has a bright side!":
            $ grrchange(2)
            play sound clock_click
            o "Everything has a bright side! Even the moon has one, and it's made of rocks!"
            m "The moon has a DARK side too, you know!"

    if anger >= ragemax:
        jump gameover

    "For a second, Orange's smile slips. She looks out the window at nothing in particular."
    o "..."
    o "Can I tell you a secret? This club used to have nine members."
    o "Now it's just me. Everyone said I was... a little too much."
    o "But that's fine! More cushions for me! And more time to read!"
    o "*smile wobbles* ...It IS fine. Right?"
    m "(I know that smile. I used to wear the angry version of it.)"

    menu:
        "It doesn't have to be fine. You're allowed to miss them.":
            $ grrchange(-1)
            play sound clock_click
            o "*blinks very fast* ...Nobody ever says that to me."
            o "Thank you. Really."

        "Being too much is better than being too little, I guess.":
            o "Ooh, I'm putting that on a bookmark!"

        "You don't have to smile about everything. It's kind of exhausting to watch.":
            $ grrchange(1)
            play sound clock_click
            o "Oh... sorry! I'll try smiling at a quieter volume!"

        "So that's why you're so desperate for a new face. You just don't want to be alone!":
            $ grrchange(2)
            play sound clock_click
            o "*flinches* ...Maybe. But you walked in here alone too, didn't you?"
            m "...That's not the same thing."

    if anger >= ragemax:
        jump gameover

    "Orange slides an empty notebook across the table. On the first page, in very careful handwriting, it says: CHAPTER ONE."
    o "Every member gets one. You don't have to write anything happy in it. Or anything at all!"
    o "So... will you join the Literature Club? We would be two! Two is a perfectly lovely number for a club!"

    menu:
        "Okay. But my first chapter isn't going to be about dust stars.":
            $ grrchange(-1)
            play sound clock_click
            o "It can be about anything you want! Welcome to the Literature Club!"

        "I'll take the notebook. No promises about the writing part.":
            o "An empty page is still a page! Welcome aboard!"

        "Fine. Just don't turn my sad stories into happy ones.":
            $ grrchange(1)
            play sound clock_click
            o "Deal! ...Though I might draw a tiny sun in the margins. *draws a tiny sun*"

        "Keep your notebook! I didn't survive three years of white walls just to get a sunshine lecture!":
            $ anger = ragemax 
            play sound clock_click
            o "Oh! Well... at least now you know where the door is! That's something to be glad about!"
            m "STOP FINDING SOMETHING TO BE GLAD ABOUT!"

    if anger >= ragemax:
        jump gameover

    $ joinclub("literature")
    show literaturebadge as badge at badgepop(1.0)
    pause 2.0
    hide badge
    with dissolve

    stop music

    jump clubhub


label photographyclub:

    play music photom

    scene photoroom at mawile(2)
    with dissolve


    m "..."
    m "Okay, Photography Club. Just smiling and taking pictures. Nothing to get mad about."

    show strawberry at mawile(3.5), budew(320, 170)
    with dissolve

    "Photography President suddenly drops into a crouch, aiming a massive zoom lens right at you."

    st "Hold still! Don't blink! Look at the hallway shadow cutting across your shoulder. It's just like a rare forest beetle peeking out from under a mossy log! Isn't nature's lighting incredible?!"
    m "Did you just call me a beetle?!"

    menu:
        "Uh, thanks? I didn't even notice the lighting, honestly.":
            $ grrchange(-1)
            play sound clock_click
            st "Natural talent! You don't even have to try to look dramatic!"

        "Sorry, I was just standing by the door. Am I in your shot?":
            st "In my shot? You are the shot! Come on in!"

        "Stop pointing that giant lens at me like I'm a bug.":
            $ grrchange(1)
            play sound clock_click
            st "Ooh, defensive posture! Just like a startled badger! Amazing!"
            m "(Breathe in... breathe out... do not smash the camera.)"

    if anger >= ragemax:
        jump gameover


    st "I spend hours hiding in the school bushes just to catch a caterpillar turning into a butterfly. Every tiny twitch tells a whole story! What's the coolest thing you've ever watched up close?"

    menu:
        "Watching a summer storm clear up from my window. Pretty peaceful.":
            $ grrchange(-1)
            play sound clock_click
            st "Classic! Dramatic sky gradients, ten out of ten lighting!"

        "Honestly, mostly just dust floating around in a quiet room.":
            st "Ooh, minimalist! Macro shots of dust motes are super artsy!"

        "People leaving me alone. That's always nice to watch.":
            $ grrchange(1)
            play sound clock_click
            st "Haha, a lone wolf! Very cinematic, great silhouette potential!"

        "Wait, you hide in the bushes?! That's just creepy!":
            $ grrchange(2)
            play sound clock_click
            st "It's called wildlife camouflage! Totally different!"
            m "It's really not!"

    if anger >= ragemax:
        jump gameover


    st "Everything looks cooler when you zoom way in! Look at this close up I took of a ladybug.You can practically hear its little heart beating! Why do you look so tense, by the way? You're squinting like a nocturnal owl spotted in broad daylight!"
    m "(First a beetle, now an owl...)"

    menu:
        "Sorry, the hallway light is just super bright. Cool ladybug photo, though.":
            $ grrchange(-1)
            play sound clock_click
            st "Right?! Took me forty-five minutes on my stomach to get that angle!"

        "I just have one of those faces. And yeah, cameras catch a lot of detail.":
            st "Resting intense face! Great for moody black and white portraits!"

        "Maybe because you're shoving a photo two inches from my nose.":
            $ grrchange(1)
            play sound clock_click
            st "Oops, my bad! Got carried away by the composition!"

        "Stop narrating me like I'm on a nature documentary!":
            $ grrchange(2)
            play sound clock_click
            st "Fascinating! Vocal protest when cornered! Click!"
            with Fade(0.1, 0.0, 0.5, color="#fff")
            m "DID YOU JUST TAKE A PICTURE OF ME?!"

    if anger >= ragemax:
        jump gameover


    st "That's the magic of photography, one click and a fleeting second lasts forever! Don't curl up like a shy hedgehog now. Tell me, how do you get a nervous subject to finally relax and lower its quills?"

    menu:
        "Usually by giving them a little space so they don't feel cornered.":
            $ grrchange(-1)
            play sound clock_click
            st "Good tip! Stepping back two paces... see? Total pro!"

        "Time, mostly. People warm up at their own pace.":
            st "Patience is everything in this club. You already get it!"

        "Definitely not by poking them with a camera every five seconds.":
            $ grrchange(1)
            play sound clock_click
            st "Fair point. Lens cap is going on... for now."

        "I'm not a hedgehog! Stop treating this room like a petting zoo!":
            $ grrchange(2)
            play sound clock_click
            st "Ooh, fiery! Don't move, the lighting on your angry eyebrows is incredible!"
            m "I'M NOT POSING FOR YOU!"

    if anger >= ragemax:
        jump gameover


    st "You really hate being in front of the lens, huh? That's totally fine tbh. The best photographers hide behind the camera anyway! If I hand you a spare one, what are you pointing it at first?"

    menu:
        "Probably the sunlight coming through the window. Looks nice in here.":
            $ grrchange(-1)
            play sound clock_click
            st "Backlighting! Oh, you have a natural eye for drama!"

        "Honestly, probably the floor while I figure out which button takes the photo.":
            st "Haha, accidental shoe shots are a rite of passage!"

        "Anything that isn't me. Being behind the camera sounds way safer.":
            $ grrchange(1)
            play sound clock_click
            st "See? The viewfinder is basically a shield for introverts!"

        "The exit sign, so I remember how to leave if you take one more photo of me!":
            $ grrchange(2)
            play sound clock_click
            st "Ooh, symbolic framing! Very indie film!"
            m "I wasn't being artsy, I was threatening to leave!"

    if anger >= ragemax:
        jump gameover


    "Photography President holds out a spare camera strap with a huge grin."

    st "Every expedition needs a quiet observer who spots things the rest of us miss! Come on, grab a strap! Want to join the Photography Club and explore with us?"

    menu:
        "Sure, as long as I get to stay behind the camera.":
            $ grrchange(-1)
            play sound clock_click
            st "Deal! Welcome to the club! Let's go hunt for cool shadows!"

        "I'll take the strap, just no flash photography in my face.":
            st "Cross my heart! Natural light only!"

        "Fine, whatever. Just don't compare me to any more bugs.":
            $ grrchange(1)
            play sound clock_click
            st "No promises! You have very beetle-like charisma!"

        "Keep your camera! I'm done being a specimen on your roll of film!":
            $ anger = ragemax    # instant loss
            play sound clock_click
            st "Aww, the rare specimen escaped into the wild! Wait, come back!"
            m "DELETE THOSE PHOTOS!"

    if anger >= ragemax:
        jump gameover

    $ joinclub("photography")
    show photobadge as badge at badgepop(1.0)
    pause 2.0
    hide badge
    with dissolve

    stop music

    jump clubhub


label sportsclub:

    play music sportsm

    scene sportsaloon at mawile(2)
    with dissolve

    m "..."
    m "Okay, Sports Club. Just normal athletic people. Run around, throw a ball, go home. Easy."
    m "Nothing to get mad about."

    show basketballerspice at mawile(3.5), budew(320, 170)
    with dissolve

    "Basketball Captain stops dribbling, looks you up and down, and blocks the path with a smirk."

    p "Whoa, hold up. Did the chess club get lost on the way to the library? Look at you standing there like a stiff statue. You sure you're in the right room, rookie?"
    m "I literally just walked through the door!"

    menu:
        "Sorry, didn't mean to interrupt practice. I'm actually looking to join a club.":
            $ grrchange(-1)
            play sound clock_click
            p "Join this club? Ha! Man, you don't even look like you own sneakers."

        "Just checking out the gym. Didn't realize I needed a permission slip.":
            p "You don't, just a pulse faster than a turtle's."

        "Funny how the guy yelling across the whole gym is complaining about me standing still.":
            $ grrchange(1)
            play sound clock_click
            p "Ooh, the statue talks! Still doesn't mean you belong on my court, though."
            m "(Do NOT throw his basketball at his head... deep breaths...)"

    if anger >= ragemax:
        jump gameover

    "Basketball Captain bounces the ball sharply right in front of you before snatching it back with a cocky grin."

    p "Careful not to blink! The wind from that pass might blow you straight back into the hallway! Look, we play hard in here. Why would I let someone join who looks like they'd pass out after one lap?"

    menu:
        "I might not be the fastest, but I'm willing to put in the work and learn.":
            $ grrchange(-1)
            play sound clock_click
            p "Yeah, yeah, everyone says that until we start doing sprints."

        "I'm not trying to be the star player. I just want to hang out and help where I can.":
            p "We already have a water boy, pal. Try again."

        "Maybe give me five minutes on the court before deciding what I can and can't do?":
            $ grrchange(1)
            play sound clock_click
            p "Five minutes? Bro, you look winded just standing there."

        "Keep bragging like that and let's see how fast you run when I'm chasing you!":
            $ grrchange(2)
            play sound clock_click
            p "Whoa, chill out! Nobody wants a foul before the game even starts!"
            m "I'm NOT mad! Why does everyone keep telling me to chill?!"

    if anger >= ragemax:
        jump gameover


    p "Alright, enough chitchat! My squads waiting and these three pointers won't shoot themselves. Try not to trip over your own shoelaces while I'm gone."

    hide basketballerspice
    with dissolve

    show watermelongirl at mawile(3.5), budew(320, 170)
    with dissolve

    "He jogs back onto the court. A second later, the Cheerleader Captain walks over with a warm, apologetic smile and lowers her pom-poms."

    w "Hey! Sorry about him, he thinks trash talking is a mandatory warm up exercise. I'm the cheer captain! Honestly, it's really nice seeing a new face in here. Are you doing okay after all that loud gym energy?"

    menu:
        "Yeah, I'm fine. Thanks for coming over, that guy was kind of a lot.":
            $ grrchange(-1)
            play sound clock_click
            w "Tell me about it! Once you get past the ego, he's mostly harmless, I promise."

        "I've dealt with worse. Just trying to survive my club hunting tour.":
            w "Haha, club hunting can be brutal! You definitely picked the loudest stop on the map."

        "Does he always act like he owns the entire building?":
            $ grrchange(1)
            play sound clock_click
            w "Only when he's holding a basketball. Which is... okay, yeah, pretty much always."

        "I came here to make friends, not get roasted by a guy in sweatbands!":
            $ grrchange(2)
            play sound clock_click
            w "I totally get it! Take a deep breath—you don't have to prove anything to him."
            m "(Okay... she's actually nice. Calm down, calm down.)"

    if anger >= ragemax:
        jump gameover


    w "People think cheerleading is just doing backflips and yelling, but really it's about keeping everyone's spirits up when things get stressful. You look like you've been carrying a lot on your shoulders lately. What helps you unwind when a day feels way too long?"

    menu:
        "Honestly, just sitting somewhere quiet where nobody expects me to perform.":
            $ grrchange(-1)
            play sound clock_click
            w "That sounds super peaceful. Even on a loud team, everyone needs a breather."

        "Just taking things one step at a time until the day is over.":
            w "Solid strategy! Slow and steady still wins the race."

        "Usually avoiding people who ask me twenty questions in a row.":
            $ grrchange(1)
            play sound clock_click
            w "Oops, message received! I'll dial back the interview questions, sorry!"

        "Nothing helps when people constantly get on my nerves for no reason!":
            $ grrchange(2)
            play sound clock_click
            w "Hey, fair enough! Let's just let the gym noise fade into the background for a second."
            m "Sorry... I'm trying not to snap. Really."

    if anger >= ragemax:
        jump gameover

    w "You know what? Every loud, chaotic team actually needs someone calm and grounded on the sidelines. Someone who doesn't panic when things get messy. You don't have to do splits or shoot hoops. Could you see yourself hanging out with us if nobody forced you into the spotlight?"

    menu:
        "No backflips and no pressure? Honestly, that sounds pretty doable.":
            $ grrchange(-1)
            play sound clock_click
            w "Yay! See? Zero pressure, maximum good vibes!"

        "I guess sitting on the bleachers and keeping score wouldn't be too bad.":
            w "We desperately need someone who can actually count the score right!"

        "Only if the basketball guy agrees to keep his comments to himself.":
            $ grrchange(1)
            play sound clock_click
            w "Leave him to me. I know how to keep him in line!"

        "Hanging around a bunch of screaming teenagers sounds like my personal nightmare!":
            $ grrchange(2)
            play sound clock_click
            w "Haha, okay, fair! We can be a little deafening when we're hyped up."
            m "A little?!"

    if anger >= ragemax:
        jump gameover


    show watermelongirl at mawile(3.5), budew(520, 170)
    show basketballerspice at mawile(3.5), budew(120, 170)
    with dissolve

    "Wiping sweat off his forehead with a towel, the Basketball Captain jogs back over. The Cheerleader Captain taps his arm with a sweet, firm smile."

    w "Hey! Tell them they're on the team. We really need someone cool-headed on the bench."

    "The Basketball Captain blinks, looks at her, then shrugs with a smirk."

    p "Well, if the boss says you're in, I'm not gonna argue with the squad captain. Grab a spot on the bench and keep the scoreboard running. So are you joining the Sports Club or what?"

    menu:
        "Keeping track of the score sounds great, as long as I don't have to run laps.":
            $ grrchange(-1)
            play sound clock_click
            p "Deal. Welcome to the squad, rookie. Try not to fall asleep on the bench!"

        "Alright, I'll take the seat at the end of the bench.":
            p "Works for me. Just hand me a water bottle during timeouts."

        "Fine, I'm in. Just don't expect me to wave pom-poms or cheer.":
            $ grrchange(1)
            play sound clock_click
            w "Don't worry, I've got the cheering covered for both of us! Welcome aboard!"

        "Hard pass! I didn't walk in here to be a benchwarmer for Mr. Ego!":
            $ anger = ragemax    # instant loss
            play sound clock_click
            p "Whoa, somebody's overheating! Better get out of the gym before you pull a muscle!"
            m "I DON'T EVEN HAVE MUSCLES, I'M A FRUIT!"

    if anger >= ragemax:
        jump gameover


    $ joinclub("sports")
    show sportbadge as badge at badgepop(1.0)
    pause 2.0
    hide badge
    with dissolve

    stop music

    jump clubhub


label scienceclub:

    play music sciencem

    scene lab at mawile(2)
    with dissolve

    m "..."
    m "Alright, round two. Science people just read textbooks and wear lab coats. Totally normal."
    m "Nothing to get mad about."

    show onion at mawile(3.5), budew(320, 170)
    with dissolve

    "Science President spins around in safety goggles, holding a beaker pouring out thick purple smoke."

    s "Eureka! Wait, did you just walk through my invisible anti-gravity field?! Quick, tell me if your kneecaps feel magnetic right now!"
    m "My... kneecaps?!"

    menu:
        "Uh, pretty sure gravity is still working just fine on me.":
            $ grrchange(-1)
            play sound clock_click
            s "Fascinating! A non-reactive specimen! That makes you statistically rare!"

        "I wasn't really paying attention to the floor when I walked in.":
            s "Unobservant, yet brave! Classic lab assistant material!"

        "If your field works as well as your smoke alarm, I think my knees are safe.":
            $ grrchange(1)
            play sound clock_click
            s "Ha! Jokes on you, I disconnected the alarm last Tuesday!"
            m "(Why did I even open this door...)"

    if anger >= ragemax:
        jump gameover

    s "Most people scream when they see purple vapor, which ruins the room's acoustics. Tell me, how do you feel about replacing normal oxygen with lemon-scented helium?"

    menu:
        "Regular air works great for me, thanks, though lemon helium sounds... creative.":
            $ grrchange(-1)
            play sound clock_click
            s "A polite traditionalist! I respect a mind that appreciates bold aromas!"

        "I'll wait to hear how the first volunteer sounds before trying it.":
            s "Smart! Always let someone else go first. That's basically the scientific method!"

        "I really don't feel like sounding like a squeaky toy today.":
            $ grrchange(1)
            play sound clock_click
            s "Aww, where's your sense of adventure? High-pitched yelling is hilarious!"

        "Stop messing with the air and just let me breathe normally!":
            $ grrchange(2)
            play sound clock_click
            s "Ooh, look at that vocal projection! Your lung capacity is off the charts!"
            m "I'm NOT a test subject!"

    if anger >= ragemax:
        jump gameover


    s "Right now, I'm trying to teach this pickle how to predict next Tuesday's weather using static electricity. What do you think it needs? More voltage, or a better pep talk?"
    m "(Is this guy serious right now?)"

    menu:
        "Maybe just put it by the window so it can see the clouds.":
            $ grrchange(-1)
            play sound clock_click
            s "Brilliant! Visual data! Why didn't I think of giving the pickle a view?!"

        "Either way, it's probably not gonna argue with your forecast.":
            s "Exactly! Zero backtalk. Easily my most reliable lab partner."

        "It's a pickle, dude. It doesn't care about Tuesday.":
            $ grrchange(1)
            play sound clock_click
            s "Not with that attitude! You're hurting its morale!"

        "Are you actually doing science in here or just wasting my time?!":
            $ grrchange(2)
            play sound clock_click
            s "Aha! You're a secret inspector sent by the cafeteria committee, aren't you?!"
            m "What?! No! Why would the cafeteria care about a pickle?!"

    if anger >= ragemax:
        jump gameover

    "Science President places a tin-foil funnel on top of his head."

    s "Science isn't about boring rules, it's about asking 'why not?' until the ceiling turns green! If you could erase one law of physics for an afternoon, which one goes first?"

    menu:
        "Inertia. Getting up and walking over here took way too much effort.":
            $ grrchange(-1)
            play sound clock_click
            s "Relatable! Imagine floating straight from bed to class. Pure efficiency!"

        "Whichever one keeps all this dust floating around the room.":
            s "That's just static charge from the toaster! You get used to it!"

        "Breaking physics sounds like a fast way to make a giant mess.":
            $ grrchange(1)
            play sound clock_click
            s "You call it a mess, I call it abstract data!"

        "Can we erase the rule where people ask me ridiculous questions?!":
            $ grrchange(2)
            play sound clock_click
            s "Whoa, careful! You're vibrating with so much static you might fry my equipment!"
            m "I'm gonna fry something in a second!"

    if anger >= ragemax:
        jump gameover

    "Science President hands you a blank sticker with a giant question mark drawn on it."

    s "Every great lab needs a wild card. Someone who stays cool while the test tubes are bubbling over! If I put you in charge of our next mystery project, what's the first thing you'd test?"

    menu:
        "Whether the lid actually fits the jar before shaking it.":
            $ grrchange(-1)
            play sound clock_click
            s "Basic containment! Honestly, that alone would save us four mops a week!"

        "Which labels are still readable after the smoke clears.":
            s "Practical! Mystery jars are fun until nobody remembers which one is glue."

        "Where the nearest fire extinguisher is. Just in case.":
            $ grrchange(1)
            play sound clock_click
            s "Behind the skeleton poster! Though foam ruins the vibe."

        "How fast I can throw that bubbling beaker out the window!":
            $ grrchange(2)
            play sound clock_click
            s "Brute force! Terrible for the glass budget, amazing for stress relief!"
            m "Stop encouraging me!"

    if anger >= ragemax:
        jump gameover


    s "Grounded wire or total wild card, my lab always has room for an anomaly! Grab a pair of slightly melted goggles, are you officially joining the Science Club?"

    menu:
        "As long as I can stand right next to the open window, I'm in.":
            $ grrchange(-1)
            play sound clock_click
            s "Deal! Welcome to the club! Don't touch the glowing toaster!"

        "I'll put the goggles on, but I'm keeping my hands in my pockets.":
            s "Fair enough! Safety first. Well, safety third!"

        "Fine, just don't expect me to clap when something blows up.":
            $ grrchange(1)
            play sound clock_click
            s "No applause needed! A dramatic gasp works just fine!"

        "Keep your melted goggles! I'm done being anyone's lab rat!":
            $ anger = ragemax 
            play sound clock_click
            s "Fascinating! Spontaneous combustion, purely emotional, zero chemicals!"
            m "I'M OUT OF HERE!"

    if anger >= ragemax:
        jump gameover

    $ joinclub("science")
    show sciencebadge as badge at badgepop(1.0)
    pause 2.0
    hide badge
    with dissolve

    stop music

    jump clubhub


label mathclub:

    play music mathsm

    scene mathclass at mawile(2)
    with dissolve


    m "..."
    m "Okay, deep breaths. Just be normal. Say hi, join the club, make friends."
    m "How hard can math nerds be?"

    show kiwi at mawile(3.5), budew(320, 170)
    with dissolve

    "Math President stares at the doorway without blinking."

    k "You're blocking twelve percent of the ceiling light. State your business, or calculate how fast you can close the door."
    m "Twelve percent?! Who measures that?!"

    menu:
        "Sorry, my bad. I'll step inside so I'm not in the way.":
            $ grrchange(-1)
            play sound clock_click
            k "Efficient. Light levels restored. You may speak."

        "I'm just looking around before I decide if I want to stay.":
            k "Browsing wastes time. Still, observation is acceptable."

        "What, do I need a math degree just to stand in a doorway?":
            $ grrchange(1)
            play sound clock_click
            k "No. Just basic spatial awareness. Which you currently lack."
            m "(Keep it together... do NOT yell on day one.)"

    if anger >= ragemax:
        jump gameover


    k "Small talk is statistically useless. People bump into each other, make noise, and accomplish nothing. Why are you trying to join a perfectly quiet room?"

    menu:
        "I just wanted to meet people and try something new.":
            $ grrchange(-1)
            play sound clock_click
            k "An illogical hobby. Though... curiosity is how most formulas start."

        "I don't know, I was tired of sitting alone all day.":
            k "Fair. Sitting alone has zero variables. Very boring data."

        "Are you always this welcoming, or am I special?":
            $ grrchange(1)
            play sound clock_click
            k "I treat all unscheduled interruptions with equal suspicion."

        "Relax, I'm not going to ruin your precious little math club!":
            $ grrchange(2)
            play sound clock_click
            k "Your volume is already a forty percent increase over our daily average."
            m "I'm NOT yelling! This is my normal voice!"

    if anger >= ragemax:
        jump gameover

    k "Most people here run on pure logic. You, however, look like you're two seconds away from snapping a pencil in half. Do you actually think things through, or do you just get mad when things go wrong?"

    menu:
        "I'm trying to stay calm and think before I react. Mostly.":
            $ grrchange(-1)
            play sound clock_click
            k "Self-awareness is a decent starting point. Better than nothing."

        "Depends on the day. Sometimes the math just doesn't math.":
            k "That is grammatically incorrect, yet surprisingly accurate."

        "I wouldn't get mad if people stopped analyzing my face!":
            $ grrchange(1)
            play sound clock_click
            k "Noted. Emotional volatility: extremely high."

        "Say that again and see what happens to your chalkboard.":
            $ grrchange(2)
            play sound clock_click
            k "Threatening school property is a net negative. Calm down."
            m "I'm calm! Look how calm I am!"

    if anger >= ragemax:
        jump gameover


    k "Being alone has zero drama and zero friction. Why force yourself into a club if socializing clearly stresses you out?"

    menu:
        "Because being alone all the time gets old. I want to change.":
            $ grrchange(-1)
            play sound clock_click
            k "Hmm. Voluntary discomfort for long-term growth. Respectable."

        "Look, I'm already here, might as well see how it goes.":
            k "Sunk cost fallacy. Not very scientific, but common."

        "I'm not stressed! Why does everyone keep saying that?!":
            $ grrchange(1)
            play sound clock_click
            k "Your eyebrow is twitching at roughly three beats per second."

        "Maybe I just wanted to see if anyone here actually has a soul!":
            $ grrchange(2)
            play sound clock_click
            k "Souls cannot be measured. Therefore, irrelevant."

    if anger >= ragemax:
        jump gameover

    k "Pop quiz. Imagine a dot trapped inside a closed triangle with no exit. What's the logical first step?"
    m "Wait, is this an actual math test?!"
    k "Answer the question."

    menu:
        "Check the corners? Maybe there's a gap where the lines meet.":
            $ grrchange(-1)
            play sound clock_click
            k "Correct. Always inspect the vertices first. Impressive."

        "Erase one of the lines. Problem solved.":
            k "Cheating. Technically effective, though."

        "Why would a dot even go inside a stupid triangle?!":
            $ grrchange(1)
            play sound clock_click
            k "It's a hypothetical scenario. Do not argue with the geometry."

        "I'd punch a hole straight through the wall and leave!":
            $ grrchange(2)
            play sound clock_click
            k "Brute force. Zero elegance. Completely on-brand for you."

    if anger >= ragemax:
        jump gameover


    "Math President scribbles a tiny checkmark in her notebook and looks up."

    k "Enough data. You can take the desk in the back corner, as long as you stay quiet and don't start any fights. Deal?"

    menu:
        "Deal. A quiet corner sounds great, actually.":
            $ grrchange(-1)
            play sound clock_click
            k "Good. Welcome to the Math Club. Don't touch my ruler."

        "Fine by me. I'll just do my own thing over there.":
            k "Acceptable. Minimal interaction is ideal."

        "Sure, as long as nobody bothers me first.":
            $ grrchange(1)
            play sound clock_click
            k "Nobody here talks anyway. You'll be fine."

        "Keep your corner! I'm done taking orders from a human calculator!":
            $ grrchange(2)
            play sound clock_click
            k "Fascinating. A complete emotional meltdown in under three minutes."
            m "UGHHH! Forget this!"

            if anger >= ragemax:
                jump gameover

            jump clubhub

    if anger >= ragemax:
        jump gameover

    $ joinclub("math")
    show mathbadge as badge at badgepop(1.0)
    pause 2.0
    hide badge
    with dissolve

    stop music

    jump clubhub


label gameover:

    hide screen ragebar

    stop music

    scene blackscreen at mawile(10)

    m "..."
    m "I had a tantrum again."
    m "I could've predicted. I am nothing but a little tomato with anger issues. No one will like me."

    return


label gameend:

    hide screen ragebar

    stop music

    m "Well, today was a good day after all. I joined some fun clubs. I just hope this is  a new beginning..."

    return
