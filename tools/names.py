"""League shorthand -> (canonical name, NFL team). Extend as new shorthands show up."""
import re
def key(raw): return re.sub(r'[^a-z]', '', (raw or '').lower())
PL = {  # key: (name, team)
 'maye': ('Drake Maye', 'NE'), 'mahomes': ('Patrick Mahomes', 'KC'), 'purdy': ('Brock Purdy', 'SF'), 'love': ('Jordan Love', 'GB'), 'jlove': ('Jordan Love', 'GB'),
 'dak': ('Dak Prescott', 'DAL'), 'cousins': ('Kirk Cousins', 'LV'), 'winston': ('Jameis Winston', 'NYG'), 'stroud': ('C.J. Stroud', 'HOU'), 'byoung': ('Bryce Young', 'CAR'), 'young': ('Bryce Young', 'CAR'),
 'rodgers': ('Aaron Rodgers', 'PIT'), 'stafford': ('Matthew Stafford', 'LAR'), 'caleb': ('Caleb Williams', 'CHI'), 'jallen': ('Josh Allen', 'BUF'), 'allen': ('Josh Allen', 'BUF'), 'brissett': ('Jacoby Brissett', 'ARI'),
 'kwalker': ('Kenneth Walker', 'KC'), 'walker': ('Kenneth Walker', 'KC'), 'warren': ('Jaylen Warren', 'PIT'), 'jwarren': ('Jaylen Warren', 'PIT'),
 'javwilliams': ('Javonte Williams', 'DAL'), 'javwill': ('Javonte Williams', 'DAL'), 'cook': ('James Cook', 'BUF'), 'jcook': ('James Cook', 'BUF'), 'bijan': ('Bijan Robinson', 'ATL'),
 'kwilliams': ('Kyren Williams', 'LAR'), 'jtaylor': ('Jonathan Taylor', 'IND'), 'taylor': ('Jonathan Taylor', 'IND'), 'stevenson': ('Rhamondre Stevenson', 'NE'), 'rstevenson': ('Rhamondre Stevenson', 'NE'),
 'rstephenson': ('Rhamondre Stevenson', 'NE'), 'rstvenson': ('Rhamondre Stevenson', 'NE'), 'swift': ("D'Andre Swift", 'CHI'), 'allgier': ('Tyler Allgeier', 'ARI'), 'henry': ('Derrick Henry', 'BAL'),
 'chubba': ('Chuba Hubbard', 'CAR'), 'hubbard': ('Chuba Hubbard', 'CAR'), 'irving': ('Bucky Irving', 'TB'), 'ewilson': ('Emanuel Wilson', 'SEA'), 'cmc': ('Christian McCaffrey', 'SF'),
 'mlyoyd': ('MarShawn Lloyd', 'GB'), 'mlloyd': ('MarShawn Lloyd', 'GB'), 'tuten': ('Bhayshul Tuten', 'JAX'), 'jeanty': ('Ashton Jeanty', 'LV'),
 'lamb': ('CeeDee Lamb', 'DAL'), 'olave': ('Chris Olave', 'NO'), 'mcmillan': ('Tetairoa McMillan', 'CAR'), 'tet': ('Tetairoa McMillan', 'CAR'), 'watson': ('Christian Watson', 'GB'), 'cwatson': ('Christian Watson', 'GB'),
 'pickens': ('George Pickens', 'DAL'), 'nabers': ('Malik Nabers', 'NYG'), 'evans': ('Mike Evans', 'SF'), 'dk': ('DK Metcalf', 'PIT'), 'golden': ('Matthew Golden', 'GB'), 'coker': ('Jalen Coker', 'CAR'),
 'pwash': ('Parker Washington', 'JAX'), 'nico': ('Nico Collins', 'HOU'), 'jsn': ('Jaxon Smith-Njigba', 'SEA'), 'london': ('Drake London', 'ATL'), 'puka': ('Puka Nacua', 'LAR'), 'dadams': ('Davante Adams', 'LAR'),
 'adams': ('Davante Adams', 'LAR'), 'zayflow': ('Zay Flowers', 'BAL'), 'flowers': ('Zay Flowers', 'BAL'), 'mclaurin': ('Terry McLaurin', 'WAS'), 'kallen': ('Keenan Allen', 'IND'), 'dboston': ('Denzel Boston', 'CLE'),
 'ttucker': ('Tre Tucker', 'LV'), 'worthy': ('Xavier Worthy', 'KC'), 'downs': ('Josh Downs', 'IND'), 'kcoleman': ('Keon Coleman', 'BUF'), 'mwilson': ('Michael Wilson', 'ARI'), 'burden': ('Luther Burden', 'CHI'),
 'odunze': ('Rome Odunze', 'CHI'), 'gwilson': ('Garrett Wilson', 'NYJ'),
 'kraft': ('Tucker Kraft', 'GB'), 'likely': ('Isaiah Likely', 'NYG'), 'bowers': ('Brock Bowers', 'LV'), 'kincaid': ('Dalton Kincaid', 'BUF'), 'higbee': ('Tyler Higbee', 'LAR'), 'kittle': ('George Kittle', 'SF'),
 'mcbride': ('Trey McBride', 'ARI'), 'jjohnson': ('Juwan Johnson', 'NO'), 'andrews': ('Mark Andrews', 'BAL'), 'kelce': ('Travis Kelce', 'KC'), 'waller': ('Darren Waller', 'CAR'), 'TE:henry': ('Hunter Henry', 'NE'),
 'goedart': ('Dallas Goedert', 'PHI'), 'goedert': ('Dallas Goedert', 'PHI'), 'friemuth': ('Pat Freiermuth', 'PIT'), 'freiermuth': ('Pat Freiermuth', 'PIT'), 'fanin': ('Harold Fannin', 'CLE'), 'fannin': ('Harold Fannin', 'CLE'),
 'gronk': ('Rob Gronkowski (retired)', ''),
 # kickers
 'folk': ('Nick Folk', 'ATL'), 'boswell': ('Chris Boswell', 'PIT'), 'little': ('Cam Little', 'JAX'), 'schrader': ('Spencer Shrader', 'IND'), 'shraeder': ('Spencer Shrader', 'IND'), 'scrader': ('Spencer Shrader', 'IND'),
 'shrader': ('Spencer Shrader', 'IND'), 'smack': ('Trey Smack', 'GB'), 'myers': ('Jason Myers', 'SEA'), 'fairbain': ("Ka'imi Fairbairn", 'HOU'), 'fairbairn': ("Ka'imi Fairbairn", 'HOU'), 'zvada': ('Dominik Zvada', 'NYG'),
 'aubrey': ('Brandon Aubrey', 'DAL'), 'bass': ('Tyler Bass', 'BUF'), 'santos': ('Cairo Santos', 'CHI'), 'loop': ('Tyler Loop', 'BAL'), 'gay': ('Matt Gay', 'LV'), 'borregalis': ('Andres Borregales', 'NE'),
 'borregales': ('Andres Borregales', 'NE'), 'butker': ('Harrison Butker', 'KC'), 'elliott': ('Jake Elliott', 'PHI'), 'piniero': ('Eddy Pineiro', 'SF'), 'pineiro': ('Eddy Pineiro', 'SF'), 'jsanders': ('Jason Sanders', 'NYJ'),
 'mcglaughlin': ('Chase McLaughlin', 'TB'), 'mclaughlin': ('Chase McLaughlin', 'TB'), 'reichard': ('Will Reichard', 'MIN'),
}
DF = {'chiefs': 'KC', 'kc': 'KC', 'steelers': 'PIT', 'carolina': 'CAR', 'panthers': 'CAR', 'giants': 'NYG', 'pats': 'NE', 'patriots': 'NE', 'rams': 'LAR', 'sanfran': 'SF', '49ers': 'SF', 'niners': 'SF',
      'ravens': 'BAL', 'colts': 'IND', 'seattle': 'SEA', 'bills': 'BUF', 'browns': 'CLE', 'cowboys': 'DAL', 'jags': 'JAX', 'jaguars': 'JAX', 'texans': 'HOU', 'eagles': 'PHI', 'bucs': 'TB', 'saints': 'NO',
      'falcons': 'ATL', 'bears': 'CHI', 'titans': 'TEN', 'jets': 'NYJ', 'raiders': 'LV', 'chargers': 'LAC', 'cardinals': 'ARI', 'packers': 'GB', 'commanders': 'WAS', 'broncos': 'DEN', 'vikings': 'MIN', 'lions': 'DET', 'dolphins': 'MIA', 'bengals': 'CIN'}
TEAMNAME = {'KC': 'Chiefs', 'PIT': 'Steelers', 'CAR': 'Panthers', 'NYG': 'Giants', 'NE': 'Patriots', 'LAR': 'Rams', 'SF': '49ers', 'BAL': 'Ravens', 'IND': 'Colts', 'SEA': 'Seahawks', 'BUF': 'Bills',
            'CLE': 'Browns', 'DAL': 'Cowboys', 'JAX': 'Jaguars', 'HOU': 'Texans', 'PHI': 'Eagles', 'TB': 'Buccaneers', 'NO': 'Saints', 'ATL': 'Falcons', 'CHI': 'Bears', 'TEN': 'Titans', 'NYJ': 'Jets',
            'LV': 'Raiders', 'LAC': 'Chargers', 'ARI': 'Cardinals', 'GB': 'Packers', 'WAS': 'Commanders', 'DEN': 'Broncos', 'MIN': 'Vikings', 'DET': 'Lions', 'MIA': 'Dolphins', 'CIN': 'Bengals'}

PL.update({
 'burrow': ('Joe Burrow', 'CIN'), 'calebw': ('Caleb Williams', 'CHI'), 'darnold': ('Sam Darnold', 'SEA'), 'geno': ('Geno Smith', 'NYJ'),
 'goff': ('Jared Goff', 'DET'), 'kmurray': ('Kyler Murray', 'MIN'), 'murray': ('Kyler Murray', 'MIN'), 'mckee': ('Tanner McKee', 'PHI'),
 'ajones': ('Aaron Jones', 'MIN'), 'ballen': ('Braelon Allen', 'NYJ'), 'barkley': ('Saquon Barkley', 'PHI'), 'birving': ('Bucky Irving', 'TB'),
 'cbrown': ('Chase Brown', 'CIN'), 'dobbins': ('J.K. Dobbins', 'DEN'), 'gibbs': ('Jahmyr Gibbs', 'DET'), 'harvey': ('RJ Harvey', 'DEN'),
 'jmason': ('Jordan Mason', 'MIN'), 'marks': ('Woody Marks', 'HOU'), 'ogordon': ('Ollie Gordon II', 'MIA'), 'ogrdon': ('Ollie Gordon II', 'MIA'),
 'pollard': ('Tony Pollard', 'TEN'), 'stephenson': ('Rhamondre Stevenson', 'NE'),
 'eriordan': ('Eli Raridon', 'NE'), 'eraridon': ('Eli Raridon', 'NE'), 'raridon': ('Eli Raridon', 'NE'), 'friermuth': ('Pat Freiermuth', 'PIT'),
 'gesicki': ('Mike Gesicki', 'CIN'), 'gisecki': ('Mike Gesicki', 'CIN'), 'hhenry': ('Hunter Henry', 'NE'), 'laporta': ('Sam LaPorta', 'DET'),
 'loveland': ('Colston Loveland', 'CHI'), 'mayer': ('Michael Mayer', 'LV'), 'mmayer': ('Michael Mayer', 'LV'), 'pitts': ('Kyle Pitts', 'ATL'), 'schultz': ('Dalton Schultz', 'HOU'),
 'ajbrown': ('A.J. Brown', 'NE'), 'asbrown': ('Amon-Ra St. Brown', 'DET'), 'stbrown': ('Amon-Ra St. Brown', 'DET'), 'bernard': ('Germie Bernard', 'PIT'),
 'gbernard': ('Germie Bernard', 'PIT'), 'boston': ('Denzel Boston', 'CLE'), 'bostoncle': ('Denzel Boston', 'CLE'), 'chase': ("Ja'Marr Chase", 'CIN'),
 'jchase': ("Ja'Marr Chase", 'CIN'), 'concepcion': ('KC Concepcion', 'CLE'), 'ctate': ('Carnell Tate', 'TEN'), 'flournoydallas': ('Ryan Flournoy', 'DAL'),
 'flournoy': ('Ryan Flournoy', 'DAL'), 'godwin': ('Chris Godwin', 'TB'), 'jamwill': ('Jameson Williams', 'DET'), 'jefferson': ('Justin Jefferson', 'MIN'),
 'kirk': ('Christian Kirk', 'SF'), 'mgolden': ('Matthew Golden', 'GB'), 'mharrison': ('Marvin Harrison Jr.', 'HOU'), 'mumpfield': ('Konata Mumpfield', 'LAR'),
 'mwashmiami': ('Malik Washington', 'MIA'), 'ocooperjets': ('Omar Cooper', 'NYJ'), 'ocooper': ('Omar Cooper', 'NYJ'), 'pop': ('Pop Douglas', 'NE'),
 'tucker': ('Tre Tucker', 'LV'), 'wilson': ('Garrett Wilson', 'NYJ'), 'gwilson': ('Garrett Wilson', 'NYJ'),
 'bates': ('Jake Bates', 'DET'), 'dcarlson': ('Daniel Carlson', 'NO'), 'carlson': ('Daniel Carlson', 'NO'), 'dicker': ('Cameron Dicker', 'LAC'),
 'fitzgerald': ('Ryan Fitzgerald', 'CAR'), 'grupe': ('Blake Grupe', 'LAR'), 'lutz': ('Wil Lutz', 'DEN'), 'mcmanus': ('Brandon McManus', ''),
 'mcpherson': ('Evan McPherson', 'CIN'), 'ryland': ('Chad Ryland', 'ARI'), 'sanders': ('Jason Sanders', 'NYJ'), 'slye': ('Joey Slye', 'TEN'),
 'smytzbrowns': ('Andre Szmyt', 'CLE'), 'szmytbrowns': ('Andre Szmyt', 'CLE'), 'szmyt': ('Andre Szmyt', 'CLE'),
})
DF.update({'dallas': 'DAL', 'detroit': 'DET', 'lions': 'DET'})

def resolve(pos, raw):
    k = key(raw)
    if not k: return ('(no pick)', '')
    if pos == 'DEF':
        t = DF[k]; return TEAMNAME[t] + ' D', t
    if pos + ':' + k in PL: return PL[pos + ':' + k]
    return PL[k]

# Week 8 shorthands
PL.update({
 'arodgers': ('Aaron Rodgers', 'PIT'), 'brisset': ('Jacoby Brissett', 'ARI'), 'daniels': ('Jayden Daniels', 'WAS'), 'jdaniels': ('Jayden Daniels', 'WAS'),
 'herbert': ('Justin Herbert', 'LAC'), 'lamar': ('Lamar Jackson', 'BAL'), 'larence': ('Trevor Lawrence', 'JAX'), 'lawrence': ('Trevor Lawrence', 'JAX'),
 'penix': ('Michael Penix Jr.', 'ATL'), 'smith': ('Geno Smith', 'NYJ'),
 'chasebrown': ('Chase Brown', 'CIN'), 'corum': ('Blake Corum', 'LAR'), 'jacobs': ('Josh Jacobs', 'GB'), 'judkins': ('Quinshon Judkins', 'CLE'),
 'mason': ('Jordan Mason', 'MIN'), 'rwhite': ('Rachaad White', 'WAS'), 'rodriguezjags': ('Chris Rodriguez Jr.', 'JAX'),
 'hock': ('T.J. Hockenson', 'MIN'), 'hockenson': ('T.J. Hockenson', 'MIN'), 'loveand': ('Colston Loveland', 'CHI'), 'okonkwo': ('Chig Okonkwo', 'WAS'),
 'okonwo': ('Chig Okonkwo', 'WAS'), 'riordan': ('Eli Raridon', 'NE'), 'strange': ('Brenton Strange', 'JAX'), 'taylorjets': ('Mason Taylor', 'NYJ'),
 'bateman': ('Rashod Bateman', 'BAL'), 'cooperjets': ('Omar Cooper', 'NYJ'), 'diggs': ('Stefon Diggs', 'WAS'), 'djmoore': ('DJ Moore', 'BUF'),
 'douglasmiami': ('Pop Douglas', 'NE'), 'flournay': ('Ryan Flournoy', 'DAL'), 'jamwilliams': ('Jameson Williams', 'DET'), 'lemonphi': ('Makai Lemon', 'PHI'),
 'lemon': ('Makai Lemon', 'PHI'), 'mcconkey': ('Ladd McConkey', 'LAC'), 'rrice': ('Rashee Rice', 'KC'), 'shakir': ('Khalil Shakir', 'BUF'),
 'thiggins': ('Tee Higgins', 'CIN'), 'wrobinson': ("Wan'Dale Robinson", 'TEN'), 'wenrob': ("Wan'Dale Robinson", 'TEN'),
 'borregeales': ('Andres Borregales', 'NE'), 'smytz': ('Andre Szmyt', 'CLE'), 'stevens': ('Drew Stevens', 'WAS'), 'szmytcle': ('Andre Szmyt', 'CLE'), 'szmythcle': ('Andre Szmyt', 'CLE'),
})
DF.update({'cincy': 'CIN'})
PL.update({'mcmanus': ('Brandon McManus', 'LAR')})
PL.update({'TE:warren': ('Tyler Warren', 'IND')})
PL.update({'douglasmiami': ('Caleb Douglas', 'MIA'), 'cdouglas': ('Caleb Douglas', 'MIA')})
# Week 9 shorthands
PL.update({
 'coleman': ('Jonah Coleman', 'DEN'), 'douglas': ('Pop Douglas', 'NE'), 'higgins': ('Tee Higgins', 'CIN'),
 'mwash': ('Malik Washington', 'MIA'), 'mwashington': ('Malik Washington', 'MIA'), 'egbuka': ('Emeka Egbuka', 'TB'),
 'jjmac': ('J.J. McCarthy', 'NYG'), 'smyth': ('Charlie Smyth', 'NO'), 'farbairn': ("Ka'imi Fairbairn", 'HOU'),
 'milton': ('Joe Milton', 'PHI'), 'ducichmiami': ('Greg Dulcich', 'MIA'), 'dulcichmiami': ('Greg Dulcich', 'MIA'),
 'nix': ('Bo Nix', 'DEN'), 'lock': ('Drew Lock', 'SEA'), 'rairdon': ('Eli Raridon', 'NE'), 'cwilliams': ('Caleb Williams', 'CHI'),
 'amitchell': ('Adonai Mitchell', 'NYJ'), 'mwillis': ('Malik Willis', 'MIA'), 'willis': ('Malik Willis', 'MIA'),
 'allgeir': ('Tyler Allgeier', 'ARI'), 'singletary': ('Devin Singletary', 'NYG'), 'awillwash': ('Antonio Williams', 'WAS'),
 'devsmith': ('DeVonta Smith', 'PHI'), 'ferguson': ('Jake Ferguson', 'DAL'), 'waddle': ('Jaylen Waddle', 'DEN'),
 'otton': ('Cade Otton', 'TB'), 'chbrown': ('Chase Brown', 'CIN'), 'mtaylor': ('Mason Taylor', 'NYJ'),
 'mcglauglin': ('Chase McLaughlin', 'TB'), 'bas': ('Tyler Bass', 'BUF'), 'hollins': ('Mack Hollins', 'NE'),
})
DF.update({'sf': 'SF', 'denver': 'DEN'})

# Week 10 shorthands
PL.update({
 'moody': ('Jake Moody', 'BAL'), 'patterson': ('Riley Patterson', 'BAL'), 'pattersonravens': ('Riley Patterson', 'BAL'),
 'rhyland': ('Chad Ryland', 'ARI'), 'smythsaints': ('Charlie Smyth', 'NO'), 'shough': ('Tyler Shough', 'NO'),
 'charbonnet': ('Zach Charbonnet', 'SEA'), 'ejihnson': ('Emmett Johnson', 'KC'), 'ejohnson': ('Emmett Johnson', 'KC'),
 'ejohnsonkc': ('Emmett Johnson', 'KC'), 'skateboo': ('Cam Skattebo', 'NYG'),
 'TE:dulcich': ('Greg Dulcich', 'MIA'), 'TE:parkinson': ('Colby Parkinson', 'LAR'), 'TE:twaren': ('Tyler Warren', 'IND'),
 'TE:twarren': ('Tyler Warren', 'IND'), 'TE:warrem': ('Tyler Warren', 'IND'),
 'dulcich': ('Greg Dulcich', 'MIA'), 'parkinson': ('Colby Parkinson', 'LAR'), 'twaren': ('Tyler Warren', 'IND'), 'twarren': ('Tyler Warren', 'IND'), 'warrem': ('Tyler Warren', 'IND'),
 'astbrown': ('Amon-Ra St. Brown', 'DET'), 'atwell': ('Tutu Atwell', 'LAR'), 'boutee': ('Kayshon Boutte', 'HOU'),
 'flornoy': ('Ryan Flournoy', 'DAL'), 'jtyson': ('Jordyn Tyson', 'NO'), 'tyson': ('Jordyn Tyson', 'NO'), 'tysonsaints': ('Jordyn Tyson', 'NO'),
 'kcconc': ('KC Concepcion', 'CLE'), 'qjohnson': ('Quentin Johnston', 'LAC'), 'tdell': ('Tank Dell', 'HOU'),
})
DF.update({'miami': 'MIA'})

# Week 11 shorthands
PL.update({'mcghlaughlin': ('Chase McLaughlin', 'TB'), 'ward': ('Cam Ward', 'TEN'), 'hampton': ('Omarion Hampton', 'LAC'),
 'TE:okangwo': ('Chig Okonkwo', 'WAS'), 'okangwo': ('Chig Okonkwo', 'WAS'), 'ayomanor': ('Elic Ayomanor', 'TEN'), 'collins': ('Nico Collins', 'HOU'),
 'jjefferson': ('Justin Jefferson', 'MIN'), 'tate': ('Carnell Tate', 'TEN')})
DF.update({'billls': 'BUF'})
PL.update({'dsmith': ('DeVonta Smith', 'PHI')})
PL.update({'ncpherson': ('Evan McPherson', 'CIN'), 'lawrences': ('Trevor Lawrence', 'JAX'), 'crod': ('Chris Rodriguez', 'JAX'), 'crodriguez': ('Chris Rodriguez', 'JAX'),
 'skattebo': ('Cam Skattebo', 'NYG'), 'barner': ('AJ Barner', 'SEA'), 'TE:barner': ('AJ Barner', 'SEA'), 'awilliams': ('Antonio Williams', 'WAS'), 'cameron': ('Josh Cameron', 'JAX'),
 'jmeyers': ('Jakobi Meyers', 'JAX'), 'meyers': ('Jakobi Meyers', 'JAX')})

# Week 13
PL.update({'elliot': ('Jake Elliott', 'PHI'), 'mayfield': ('Baker Mayfield', 'TB'), 'algeir': ('Tyler Allgeier', 'ARI'), 'algier': ('Tyler Allgeier', 'ARI'),
 'allgeier': ('Tyler Allgeier', 'ARI'), 'charbonett': ('Zach Charbonnet', 'SEA'), 'charbonnett': ('Zach Charbonnet', 'SEA'),
 'croskeymerr': ('Jacory Croskey-Merritt', 'WAS'), 'croskeymerritt': ('Jacory Croskey-Merritt', 'WAS'), 'ohampton': ('Omarion Hampton', 'LAC'),
 'engram': ('Evan Engram', 'DEN'), 'doubs': ('Romeo Doubs', 'NE'), 'harrisonjr': ('Marvin Harrison Jr.', 'HOU'), 'kupp': ('Cooper Kupp', 'SEA'),
 'mfields': ('Malachi Fields', 'NYG'), 'mumphield': ('Konata Mumpfield', 'LAR'), 'cousins': ('Kirk Cousins', 'MIN'), 'kcousins': ('Kirk Cousins', 'MIN'),
 'moody': ('Jake Moody', 'ATL'), 'K:tucker': ('Justin Tucker', 'KC'), 'WR:myers': ('Jakobi Meyers', 'JAX')})
PL.update({'': ('(no pick)', '')})

# Week 14 shorthands
PL.update({
 'mendoza': ('Fernando Mendoza', 'LV'), 'ssanders': ('Shedeur Sanders', 'CLE'), 'stoud': ('C.J. Stroud', 'HOU'),
 'bucky': ('Bucky Irving', 'TB'), 'dobbinsjags': ('J.K. Dobbins', 'JAX'), 'kswalker': ('Kenneth Walker', 'KC'),
 'monangai': ('Kyle Monangai', 'CHI'), 'monagani': ('Kyle Monangai', 'CHI'), 'monagnai': ('Kyle Monangai', 'CHI'), 'monagnia': ('Kyle Monangai', 'CHI'),
 'monangia': ('Kyle Monangai', 'CHI'), 'mongania': ('Kyle Monangai', 'CHI'), 'monganiani': ('Kyle Monangai', 'CHI'), 'monongai': ('Kyle Monangai', 'CHI'),
 'sampson': ('Dylan Sampson', 'CLE'), 'tettienne': ('Travis Etienne', 'NO'), 'vaki': ('Sione Vaki', 'DET'),
 'kinaid': ('Dalton Kincaid', 'BUF'), 'njoku': ('David Njoku', 'LAC'),
 'addison': ('Jordan Addison', 'MIN'), 'odune': ('Rome Odunze', 'CHI'), 'pbryant': ('Pat Bryant', 'DEN'), 'zflowers': ('Zay Flowers', 'BAL'),
 'jtucker': ('Justin Tucker', 'KC'), 'litle': ('Cam Little', 'JAX'),
 'downs': ('Josh Downs', 'KC'), 'kallen': ('Keenan Allen', 'SF'),
})
DF.update({'beras': 'CHI'})

# Week 15
PL.update({'deebo': ('Deebo Samuel', 'SF'), 'samuel': ('Deebo Samuel', 'SF'), 'cmc': ('Christian McCaffrey', 'SF'), 'kittle': ('George Kittle', 'SF'), 'purdy': ('Brock Purdy', 'SF')})
PL.update({'cakeb': ('Caleb Williams', 'CHI')})
DF.update({'seatle': 'SEA'})
PL.update({'arich': ('Anthony Richardson', 'IND'), 'arichardson': ('Anthony Richardson', 'IND'), 'mtaylorjets': ('Mason Taylor', 'NYJ'),
  'tremble': ('Tommy Tremble', 'CAR'), 'jcmeritt': ('Jacory Croskey-Merritt', 'WAS'), 'jcmerritt': ('Jacory Croskey-Merritt', 'WAS'),
  'ctae': ('Carnell Tate', 'TEN'), 'tuckertb': ('Sean Tucker', 'TB'), 'aubry': ('Brandon Aubrey', 'DAL')})
DF.update({'packer': 'GB', 'bucaneers': 'TB'})
PL.update({'RB:tucker': ('Sean Tucker', 'TB')})

# Week 16
PL.update({'K:sauls': ('Ben Sauls', 'NYG'), 'sauls': ('Ben Sauls', 'NYG'),
 'helm': ('Gunnar Helm', 'TEN'), 'heim': ('Gunnar Helm', 'TEN'), 'ghelm': ('Gunnar Helm', 'TEN'),
 'WR:bryant': ('Pat Bryant', 'DEN'), 'pbryant': ('Pat Bryant', 'DEN'), 'patbryant': ('Pat Bryant', 'DEN'),
 'wallaceaz': ('Harrison Wallace III', 'ARI'), 'hwallace': ('Harrison Wallace III', 'ARI'),
 'gronk': ('Rob Gronkowski', ''), 'rattler': ('Spencer Rattler', 'NO'), 'gainwell': ('Kenneth Gainwell', 'PIT')})
