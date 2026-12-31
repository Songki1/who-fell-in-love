# Writes the 48 items as a table. Usage: python make_items.py new_file.csv
"""쉬운 문항 48개를 표(csv)로 만든다. 사용법: python make_items.py 출력.csv"""
import csv, sys
# 사물1|사물2|이야깃거리|몸|뜻밖|기준|자세|사건|심리|물리
글 = """
mirror|poster|trees|ate an apple|floated in midair|slid a bit|lay|A wolf howled outside the house.|scared|square
basket|bucket|trains|drank some milk|spun in midair|tipped a bit|stood|A small boy was missing.|worried|yellow
hammer|shovel|cheese|threw a dart|glowed all night|slid a bit|lay|The lost dog came back.|glad|heavy
scarf|sock|bridges|climbed a tree|doubled in size|slid a bit|lay|A small bird died in the yard.|sad|gray
bottle|jar|paper|rode a bike|spun in midair|turned a bit|stood|The circus was coming to town.|excited|green
chair|table|clouds|peeled an orange|glowed all night|slid a bit|stood|A horse walked into a shop.|surprised|wooden
necklace|bracelet|milk|opened a door|doubled in size|turned a bit|lay|A boy got everything he wanted.|jealous|silver
broom|mop|islands|kicked a can|doubled in size|leaned a bit|stood|The firefighters saved everyone.|thankful|brown
envelope|ticket|rivers|baked a cake|floated in midair|slid a bit|lay|The speech lasted three hours.|bored|white
curtain|rug|numbers|cut some paper|spun in midair|slid a bit|lay|The room smelled of fresh bread.|pleased|red
wagon|scooter|soup|washed some socks|floated in midair|turned a bit|stood|The storm was over.|relieved|red
vase|bowl|shoes|dug a hole|doubled in size|turned a bit|stood|Thunder shook the house at midnight.|scared|smooth
candle|lantern|fish|folded a shirt|doubled in size|tipped a bit|stood|A new drug might save many lives.|hopeful|purple
box|barrel|kings|picked some flowers|glowed all night|tipped a bit|stood|The train was two hours late.|impatient|large
towel|napkin|planets|drew a circle|glowed all night|slid a bit|lay|The party was canceled.|disappointed|striped
ribbon|feather|salt|played some golf|doubled in size|slid a bit|lay|The sick child got better.|glad|pink
brick|tile|farms|took a bath|spun in midair|slid a bit|lay|The mayor stole money from children.|shocked|orange
backpack|purse|stars|cooked some rice|doubled in size|tipped a bit|lay|It rained every day that summer.|unhappy|black
oven|fridge|chess|swept the floor|floated in midair|slid a bit|stood|The street signs pointed the wrong way.|confused|white
ladder|bench|sand|ran a mile|glowed all night|slid a bit|stood|The magician made a car disappear.|amazed|metal
jacket|sweater|eggs|planted a seed|spun in midair|slid a bit|lay|The only park in town closed.|unhappy|green
pot|pan|roads|swam a lap|glowed all night|turned a bit|stood|A man hurt a small dog.|angry|round
sofa|bed|bees|pulled a rope|floated in midair|slid a bit|stood|The local team won the big game.|proud|large
skateboard|helmet|pasta|made some tea|floated in midair|tipped a bit|lay|It snowed on Christmas morning.|happy|yellow
needle|pin|coffee|carried a box|glowed all night|turned a bit|lay|There was nothing to do.|bored|thin
drum|crate|doors|ate some bread|spun in midair|turned a bit|stood|The fireworks would start soon.|excited|brown
cupboard|stool|hills|played some tennis|glowed all night|slid a bit|stood|The forest fire was out.|relieved|wooden
ring|earring|lakes|painted a wall|floated in midair|turned a bit|lay|A girl got more gifts than anyone else.|jealous|round
eraser|crayon|goats|blew a whistle|doubled in size|slid a bit|lay|A man walked on a high wire.|amazed|pink
toaster|blender|chalk|flew a plane|spun in midair|slid a bit|stood|A car alarm rang all night.|annoyed|silver
tent|bag|mountains|chewed some gum|doubled in size|slid a bit|lay|A rabbit jumped out of the cake.|surprised|orange
tire|cable|butter|blew some bubbles|floated in midair|turned a bit|lay|The bridge fell into the river.|shocked|black
tub|jug|caves|pushed a cart|glowed all night|tipped a bit|stood|A man threw trash into the river.|angry|plastic
paintbrush|marker|beans|rowed a boat|spun in midair|turned a bit|lay|The local school won a big contest.|proud|purple
rope|chain|towers|washed some dishes|floated in midair|slid a bit|lay|The ice cream shop was closed.|disappointed|thick
hose|pipe|oceans|fixed a fence|doubled in size|turned a bit|lay|A woman gave everyone a free meal.|thankful|gray
bookshelf|desk|whales|drove a car|glowed all night|slid a bit|stood|A man told a story about lost gold.|interested|heavy
hat|belt|walls|fed some ducks|floated in midair|slid a bit|lay|The garden was full of flowers.|pleased|striped
shirt|skirt|peaches|raked some leaves|spun in midair|slid a bit|lay|Children played in the warm sun.|cheerful|thin
cage|tray|lemons|stirred some soup|doubled in size|slid a bit|lay|The last tree in town fell down.|sad|metal
ball|net|tunnels|washed a window|glowed all night|turned a bit|lay|The show still had not started.|impatient|small
postcard|map|onions|lifted a rock|spun in midair|slid a bit|lay|New plants grew after the fire.|hopeful|flat
lock|hook|grapes|put on shoes|floated in midair|turned a bit|lay|The same song played ten times in a row.|annoyed|small
brush|comb|hotels|built a wall|spun in midair|slid a bit|lay|Everyone gave a different answer.|confused|plastic
mattress|quilt|ships|played the piano|glowed all night|slid a bit|lay|The river was rising fast.|worried|thick
bin|heater|snow|tied a knot|floated in midair|tipped a bit|stood|An old letter was found under the floor.|interested|square
log|stick|spiders|took a photo|spun in midair|turned a bit|lay|The sun came out after a week of rain.|happy|smooth
carpet|mat|tigers|packed a bag|doubled in size|slid a bit|lay|Everyone was ready for the party.|cheerful|flat
""".strip().splitlines()
말 = ["spoke about", "talked about", "asked about"]
마음 = ["wondered about", "thought about", "dreamed about"]
칸 = "번호 사물1 사물2 말 마음 몸 뜻밖 기준 상대 자세 공통사건 심리 물리".split()
with open(sys.argv[1], "x", encoding="utf-8-sig", newline="") as f:   # x: 이미 있으면 덮어쓰지 않는다
    w = csv.writer(f)
    w.writerow(칸)
    for i, 줄 in enumerate(글, 1):
        a, b, 거리, 몸, 뜻밖, 기준, 자세, 사건, 심리, 물리 = 줄.split("|")
        w.writerow([i, a, b, f"{말[i % 3]} {거리}", f"{마음[i % 3]} {거리}", 몸, 뜻밖, 기준, "moved a little", 자세, 사건, 심리, 물리])
