#!/usr/bin/env python3
"""Builds the ARK Services static website.

Edit the data below (contact details, services, team, clients, photos), then run:
    python3 tools/build.py .
"""
import os, sys, datetime, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import ic

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

def ver(path):
    # Short content hash, so browsers fetch fresh CSS/JS whenever it changes.
    with open(os.path.join(OUT, path), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

# ---------------------------------------------------------------- company
# Years of experience are always calculated from the founding year.
# assets/js/main.js also recalculates it in the visitor's browser, so the
# figure stays correct each new year even without rebuilding.
FOUNDED = 2002
YRS = datetime.date.today().year - FOUNDED

# ---------------------------------------------------------------- contact
PHONE1, PHONE1_T = '+91 80108 56540', '+918010856540'
PHONE2, PHONE2_T = '+91 80108 56541', '+918010856541'
EMAIL = 'contact@ark-services.com'
ADDRESS = 'A-1693, 2nd Floor, Mandir Marg, Gate-1, Greenfields, Faridabad – 121 003, Haryana, India'
FB = 'https://www.facebook.com/ARK-Services-243968849303559/'
TW = 'https://twitter.com/arkservices33'
LINKEDIN = 'https://www.linkedin.com/company/ark-services-private-limited'

# ---------------------------------------------------------------- photos
# Free-to-use photos from Unsplash (unsplash.com/license). Replace with the
# company's own project photos where possible: put files in assets/img/ and
# use e.g. 'assets/img/site-1.jpg' instead of an id.
IMG = {
 'hero': '1628158088791-89567a8e84ec', 'surveyor_tripod': '1628158088936-68ccaaa400dc',
 'total_station': '1526593714223-37c814d5aea9', 'yellow_inst': '1778041582108-2e765e738c8a',
 'crane_tripod': '1682663810771-89d21838530f', 'forest_surveyor': '1628155453612-27686cb94a25',
 'drone': '1473968512647-3e447244af8f', 'drone2': '1508444845599-5c89863b1c44', 'drone3': '1521405924368-64c5b84bec60',
 'interchange': '1508916319692-80a99da75692', 'freeway': '1496055401924-5e7fdc885742',
 'rail_forest': '1565900290200-52daa0c9faec', 'rail_yard': '1560717470-62006e1b6d0b', 'rail_field': '1685960248124-b1d7589d0cdc',
 'earth': '1446776811953-b23d57bd21aa', 'map_meeting': '1581094488379-6a10d04c0f04',
 'dam': '1606050309588-741702cceb9b', 'pylons': '1473341304170-971dccb5ac1e', 'quarry': '1571223641822-b82408a0e705',
 'port': '1724364552281-dbed323c4633', 'bridge_build': '1559843788-693858bf7338', 'bridge': '1633363961301-4f100a78e92d',
 'pipeline': '1780511441403-aad2023eaf53', 'cooling': '1630142895963-6996ae6b3a5b', 'tunnel': '1542577195-d562c6698ff3',
 'farm': '1619719826894-89d6c4fd5739', 'city': '1476385822777-70eabacbd41f', 'intersection': '1639037179118-d1a475030792',
 'river': '1448099940878-e0c48ea3a165', 'workers': '1541888946425-d81bb19240f5', 'drafting': '1503387762-592deb58ef4e',
 'site_workers': '1640101086894-7d70c3e70179', 'terrain': '1772732414979-f2f48b908fbe', 'gis_aerial': '1625428354222-ce52b4227b26',
 'road_trees': '1501276276428-88ec0b385919',
}
def src(key, w=1200):
    v = IMG[key]
    return v if '/' in v else f'https://images.unsplash.com/photo-{v}?auto=format&fit=crop&w={w}&q=80'
def img(key, alt='', w=1200, eager=False):
    lz = '' if eager else ' loading="lazy"'
    return f'<img src="{src(key, w)}" alt="{alt}"{lz} decoding="async">'

# ---------------------------------------------------------------- data
SERVICES = [
 ('topographic', 'tripod', 'total_station', 'Topographic &amp; Land Surveys',
  'Detailed ground surveys with Electronic Total Stations and DGPS, capturing every natural and built feature of a site: the foundation for the design, planning and estimation of infrastructure projects.',
  ['Contour &amp; spot-level maps', 'L-sections &amp; X-sections', 'Alignment &amp; corridor surveys', 'Boundary &amp; cadastral surveys', 'Setting-out &amp; stake-out', 'As-built surveys']),
 ('dgps', 'satellite', 'surveyor_tripod', 'DGPS / GNSS Control Surveys',
  'High-accuracy geodetic control networks established with multi-frequency DGPS receivers and tied to national datums, giving every downstream survey a reliable reference framework.',
  ['Primary &amp; secondary control', 'Benchmark &amp; TBM pillars', 'Datum transformation', 'Static &amp; RTK observations']),
 ('drone', 'drone', 'drone', 'Drone (UAV) Surveys',
  'Rapid, safe and cost-effective aerial data capture over large or inaccessible areas, processed into survey-grade orthophotos and elevation models.',
  ['High-resolution orthomosaics', 'DSM / DTM generation', 'Stockpile &amp; volumetric analysis', 'Construction progress monitoring']),
 ('lidar', 'lidar', 'terrain', 'LiDAR Mapping',
  'Aerial, mobile and terrestrial laser scanning that produces dense, accurate 3D point clouds. Ideal for corridors, terrain under vegetation and complex structures.',
  ['Classified point clouds', 'Bare-earth terrain models', '3D as-built models', 'Corridor &amp; utility mapping']),
 ('photogrammetry', 'camera', 'city', 'Photogrammetry',
  'Aerial triangulation and stereo compilation of imagery to extract accurate planimetric and height information at large mapping scales.',
  ['Aerial triangulation', 'Stereo feature extraction', 'Large-scale base maps', 'True orthophotos']),
 ('remote-sensing', 'globe', 'earth', 'Remote Sensing &amp; Satellite Mapping',
  'Processing and interpretation of multispectral and high-resolution satellite imagery for land use, change detection and resource mapping at regional scale.',
  ['Land use / land cover maps', 'Change detection', 'Vegetation &amp; water indices', 'Image rectification']),
 ('gis', 'layers', 'map_meeting', 'GIS &amp; Geospatial Analytics',
  'Turning survey and imagery data into intelligent, queryable GIS databases and analytics that support planning, asset management and decision-making.',
  ['GIS database design', 'Digitisation &amp; attribution', 'Spatial analysis &amp; modelling', 'Thematic &amp; utility mapping']),
 ('gpr', 'radar', 'site_workers', 'Ground Penetrating Radar (GPR)',
  'Non-destructive subsurface investigation that locates buried utilities, voids and structural features before excavation, reducing risk, cost and delays.',
  ['Underground utility detection', 'Utility mapping &amp; reports', 'Void &amp; cavity detection', 'Pavement &amp; structure scanning']),
 ('bathymetry', 'wave', 'river', 'Hydrographic &amp; Bathymetric Surveys',
  'Underwater terrain surveys of rivers, reservoirs, canals and ports using digital echo-sounders integrated with DGPS positioning.',
  ['River &amp; reservoir bed profiles', 'Siltation &amp; capacity studies', 'Port &amp; harbour depth charts', 'Bridge &amp; intake site surveys']),
 ('rail-highway', 'rail', 'rail_forest', 'Railway &amp; Highway Design and Estimation',
  'Survey-led design support for railway and highway projects from a team with decades of experience in national railway consultancy.',
  ['Alignment design', 'Yard &amp; station planning', 'Quantity &amp; cost estimation', 'Detailed project reports']),
 ('pre-bid', 'calc', 'drafting', 'Pre-Bid Survey &amp; Estimation',
  'Fast, reliable site surveys and quantity estimates that let contractors bid with confidence and price risk correctly.',
  ['Reconnaissance surveys', 'Quantity take-off', 'BOQ preparation', 'Feasibility inputs']),
 ('verticality', 'building', 'crane_tripod', 'Verticality &amp; Structural Monitoring',
  'Precise verticality checks and deformation monitoring of chimneys, towers, piers and high-rise structures.',
  ['Verticality checks', 'Settlement monitoring', 'Deformation surveys', 'As-built verification']),
 ('it-webgis', 'code', 'gis_aerial', 'IT &amp; WebGIS Services',
  'Web-based GIS portals, dashboards and custom software that put geospatial data in the hands of every stakeholder.',
  ['WebGIS portals', 'Asset-management dashboards', 'Mobile data-collection apps', 'Data conversion &amp; hosting']),
]

# (image, title, short text, css class)
TILES = [
 ('rail_yard', 'Railways &amp; Metro', 'Alignment, yard and station surveys for rail, metro and high-speed corridors.', 'wide'),
 ('interchange', 'Roads &amp; Highways', 'Corridor mapping, design and estimation for highways and expressways.', ''),
 ('pylons', 'Transmission Lines', 'Route surveys, tower spotting and profiles.', ''),
 ('quarry', 'Mining &amp; Minerals', 'Pit, dump and volumetric surveys.', ''),
 ('dam', 'Dams &amp; Hydropower', 'Topographic, bathymetric and monitoring surveys for water infrastructure.', 'wide'),
 ('port', 'Ports &amp; Harbours', 'Hydrographic charts and port-area mapping.', ''),
 ('intersection', 'Urban Development', 'Large-scale base maps and utility GIS.', ''),
 ('pipeline', 'Oil, Gas &amp; Pipelines', 'Route surveys and right-of-way mapping.', ''),
 ('bridge', 'Bridges', 'Site surveys, setting-out and monitoring.', ''),
 ('cooling', 'Thermal Power', 'Plant-site surveys and verticality checks.', ''),
 ('tunnel', 'Tunnels', 'Portal surveys and tunnel control networks.', ''),
 ('farm', 'Agriculture', 'Satellite-based land and crop mapping.', ''),
]
ALL_AREAS = ['Urban Development', 'Tunnels', 'Ports &amp; Harbours', 'Oil &amp; Gas', 'Railways', 'Metro &amp; Bullet Train', 'Rivers &amp; Canals',
             'Roads &amp; Highways', 'Thermal Power', 'Transmission Lines', 'Mining', 'Lakes &amp; Reservoirs', 'Hydroelectric Power',
             'Dams &amp; Bridges', 'Archaeology', 'Pipeline Surveys', 'Agriculture', 'Telecom', 'Natural Resources', 'Smart Cities']

# Client logos from the company brochure (assets/img/clients/). None = no logo yet, shown as a name tile.
CLIENTS = [
 ('RITES', 'RITES Ltd.', 'rites'), ('NHSRCL', 'National High Speed Rail Corporation', 'nhsrcl'), ('NTPC', 'NTPC Ltd.', 'ntpc'),
 ('AECOM', 'AECOM', 'aecom'), ('IRCON', 'IRCON International', 'ircon'), ('L&amp;T', 'Larsen &amp; Toubro', 'lt'),
 ('SAIL', 'Steel Authority of India', 'sail'), ('IndianOil', 'Indian Oil Corporation', 'indianoil'), ('Tata Steel', 'Tata Steel', 'tata-steel'),
 ('TCS', 'Tata Consultancy Services', 'tcs'), ('GMR', 'GMR Infra', 'gmr'), ('Kalpataru', 'Kalpataru Projects International', 'kalpataru'),
 ('IL&amp;FS', 'IL&amp;FS', 'ilfs'), ('NCC', 'NCC Ltd.', 'ncc'), ('Punj Lloyd', 'Punj Lloyd', 'punj-lloyd'),
 ('Jaypee', 'Jaypee Group', 'jaypee'), ('Scott Wilson', 'Scott Wilson', 'scott-wilson'), ('SMEC', 'SMEC Consultants', None),
 ('DLF', 'DLF Ltd.', None), ('WAPCOS', 'WAPCOS Ltd.', 'wapcos'), ('EPI', 'Engineering Projects (India) Ltd.', 'epi'),
 ('Essar Power', 'Essar Power', 'essar-power'), ('DDA', 'Delhi Development Authority', 'dda'), ('HUDA', 'Haryana Urban Development Authority', 'huda'),
 ('UPSBC', 'U.P. State Bridge Corporation', 'upsbc'), ('MapmyIndia', 'MapmyIndia', 'mapmyindia'), ('DMR', 'DMR', 'dmr'),
 ('Dilip Buildcon', 'Dilip Buildcon Ltd.', 'dilip-buildcon'), ('DRA Infracon', 'Dineshchandra R. Agrawal Infracon', 'dra-infracon'), ('Navayuga', 'Navayuga Engineering', 'navayuga'),
 ('Era Infra', 'Era Infra Engineering', 'era-infra'), ('Everest', 'Everest Industries', 'everest'), ('Energy Infratech', 'Energy Infratech Pvt. Ltd.', 'energy-infratech'),
 ('Burn Standard', 'Burn Standard Co.', 'burn-standard'), ('Shivani', 'Shivani', 'shivani'), ('ICS', 'ICS', 'ics'), ('K Consultants', 'Consultants Pvt. Ltd.', 'k-consultants'),
]

TEAM = [
 ('Heman Bansal', 'Director &amp; CEO', 'M.Tech. in Applied Geophysics'),
 ('M. A. Raju', 'Director &amp; CTO', 'B.Tech. in Civil Engineering'),
 ('Anees Khan', 'Director &amp; CTO', 'B.Tech. in Civil Engineering'),
 ('Vineet Tyagi', 'Director – Business &amp; IT', 'Master of Computer Applications'),
 ('P. N. Sharma', 'Advisor – Railway Designing &amp; Estimation', 'Ex-DGM, RITES Ltd.'),
 ('Shakeel Akhtar', 'Head – Railway &amp; Highway Design &amp; Estimation', 'Ex-JGM, RITES Ltd.'),
 ('R. S. Chauhan', 'Advisor – Survey &amp; Mapping', 'Ex-Officer Surveyor, Survey of India'),
 ('Krishna', 'General Manager', 'Operations &amp; Project Delivery'),
 ('Prem Singh', 'Head – Conventional &amp; Bathymetry Surveys', 'Field Survey Operations'),
 ('Ram Narayan Singh', 'Head – GPR Surveys', 'Subsurface Investigation'),
 ('Ritesh Raj', 'Head – GIS Division', 'GIS &amp; Remote Sensing'),
]

# Key projects, from the company brochure. Each: (id, icon, image, title, intro, [(project, location), ...])
PROJECTS = [
 ('international', 'globe', 'earth', 'Foreign Assignments',
  'Survey and engineering assignments delivered outside India, across Nepal, Bhutan and West Africa.',
  [('Topographic survey for the development of the Kathmandu – Nijgadh – Pathlaiya Terai/Madhes Expressway Fast Track Project', 'Nepal'),
   ('Preliminary engineering survey for the Janakpur – Bijalpura – Bardibas BG railway line', 'Nepal'),
   ('Topographical survey including yard designs for development of rail infrastructure from Ouaga to Tombao Mines', 'Burkina Faso, West Africa'),
   ('Topographical survey of a hydro-electric project', 'Bhutan')]),
 ('bullet-metro', 'rail', 'rail_forest', 'Bullet Train &amp; Metro Rail Projects',
  'Work on India’s first bullet train, the Mumbai – Ahmedabad High-Speed Rail Corridor, and on metro rail projects in several cities.',
  [('Survey, alignment and bridge study for the Mumbai – Ahmedabad High-Speed Railway (Bullet Train): establishment of DGPS control points and topographic survey', 'Maharashtra – Gujarat'),
   ('Staking of alignment, erection of RCC pillars and hydrological survey of the Mumbai – Ahmedabad High-Speed Rail Corridor (Package-II), including sub-surface utility mapping using GPR', 'Maharashtra – Gujarat'),
   ('Pillar fixing work for the C5 package of the Mumbai – Ahmedabad High-Speed Rail Corridor (Bullet Train)', 'Gujarat'),
   ('Supply of survey teams for the Mumbai – Ahmedabad High-Speed Railway Project, Mumbai – Ahmedabad section (Ch: 0 – 508)', 'Maharashtra – Gujarat'),
   ('Topographical survey for the Multi Modal Integration Plan for Surat Metro Phase-I stations', 'Surat, Gujarat'),
   ('Topographical survey for the metro rail connection from Rezangla Chowk, Gurugram to Sector-24, Dwarka', 'Gurugram – Delhi'),
   ('Topographical survey using DGPS, total station and auto level, with drawings and utilities collection, for feasibility &amp; DPR of extensions to Jaipur Metro and Kanpur Metro', 'Jaipur &amp; Kanpur')]),
 ('geotech', 'pick', 'workers', 'Geotechnical Investigations',
  'Soil and rock investigations along long linear corridors for railway and siding projects.',
  [('Vadodara – Godhra', '75 km'),
   ('Udhna – Nandurbar', '156 km'),
   ('Palwal to Chola via Jewar Airport', '85 km'),
   ('CCL siding, Rohini to Karkatta', '25 km')]),
 ('specialised', 'target', 'tunnel', 'Highly Specialised Works',
  'Tunnel profiling, airport control surveys, freight corridor controls and river hydrography.',
  [('Tunnel profiling works for various tunnels at Likhu HEP', 'Nepal'),
   ('Traversing and levelling survey at New Mumbai International Airport Ltd.', 'Navi Mumbai'),
   ('Providing horizontal &amp; vertical controls for the Sini – Andal section of the Dedicated Freight Corridor (DFCC)', 'Jharkhand – West Bengal'),
   ('Ganga River hydrography survey for new link construction from km 0.000 in Jharkhand to km 15.855 in Bihar', 'Jharkhand – Bihar')]),
 ('gpr', 'radar', 'site_workers', 'GPR Survey Works',
  'Ground Penetrating Radar and utility mapping for corridors, flyovers and city sewer networks.',
  [('Utility mapping / GPR survey for preparation of DPR for development of Economic Corridors, Inter Corridors and Feeder Routes to improve the efficiency of freight movement in India', '250 km'),
   ('Utility mapping / GPR survey of underground utilities for the elevated flyover at Chaupla, Bareilly', 'Uttar Pradesh'),
   ('GPR work for detecting underground sewerage pipelines', 'Faridabad, Haryana'),
   ('Utility mapping survey of underground utilities for an elevated flyover in Varanasi', 'Uttar Pradesh')]),
 ('geospatial', 'drone', 'drone', 'Photogrammetry / Drone / LiDAR / GIS Projects',
  'Large-area drone, LiDAR and satellite mapping for railways, logistics parks, transit corridors and cities.',
  [('Drone photogrammetry survey, drawings and ortho image for the traffic circulation and transport infrastructure plan for redevelopment of New Delhi Railway Station', 'New Delhi'),
   ('Engineering survey works (drone photogrammetry complemented by conventional survey) for NHAI’s Multi Modal Logistics Park (MMLP)', 'Anantapur, Andhra Pradesh'),
   ('Drone photogrammetry survey for the Varanasi MRTS corridor from BHU to BHEL', 'Varanasi, Uttar Pradesh'),
   ('Topographic survey (drone supplemented with conventional methods) for bridges/culverts, rail levels and quantity calculation on the Khairar – Yamuna South Bank railway line', '60 km'),
   ('Topographical survey using LiDAR/drone for DPR of Economic Corridors, Inter Corridors and Feeder Routes to improve freight movement in India (Lot-2 / Punjab / Pkg-1)', 'Punjab'),
   ('Drone photogrammetry and topographical survey of 250 sq. km in Delhi using drone LiDAR with RTK/PPK and DGPS, including engineering survey, GIS mapping and data analysis', 'Delhi'),
   ('Mapping of various cities for GIS work on satellite imagery', 'Multiple cities')]),
 ('pre-bid', 'calc', 'drafting', 'Pre-Bid Survey &amp; Estimation Works',
  'Drone surveys and estimates for contractors bidding on railway line, doubling and electrification works.',
  [('Construction of 3rd and 4th line between Barabanki and Malhaur stations (2 × 13.50 km), including electrification &amp; signalling, Lucknow Division (NR)', 'Uttar Pradesh'),
   ('Construction of new broad-gauge line between Ch. 192.000 and Ch. 171.640 (20.36 km), Tumkur – Chitradurga – Davanagere New Line Project', 'Karnataka'),
   ('Civil engineering work for doubling of track between Dalauda (km 305.15) and Ratlam (km 374.46), Ratlam Division, Western Railway', 'Madhya Pradesh'),
   ('Civil engineering work for doubling of track in mid-sections between Nimach (km 241.54) and Dalauda (km 305.15), Nimach – Ratlam Doubling Project (EPC mode)', 'Madhya Pradesh')]),
]

NAV = [
 ('index.html', 'Home', None),
 ('about.html', 'About', [('about.html#overview', 'Company Overview'), ('about.html#vision', 'Vision, Mission &amp; Quality')]),
 ('services.html', 'Services', [(f'services.html#{s[0]}', s[3]) for s in SERVICES]),
 ('industries.html', 'Industries', None),
 ('projects.html', 'Key Projects', [(f'projects.html#{p[0]}', p[3]) for p in PROJECTS]),
 ('clients.html', 'Clientele', None),
 ('contact.html', 'Contact', None),
]

LOGO_MARK = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img', 'ark-mark.svg')).read()
BRAND = '<a href="index.html" class="brand" aria-label="ARK Services Private Limited home"><span class="brand-mark"><img src="assets/img/ark-mark.svg?v=3" alt="ARK logo" width="47" height="52"></span><span class="brand-text"><strong>ARK SERVICES</strong><span>Private Limited</span></span></a>'

# ---------------------------------------------------------------- layout
def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b1f3a">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{src('hero', 1200)}">
<link rel="icon" href="assets/img/favicon.svg?v=3" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={ver('assets/css/style.css')}">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''

def header():
    items = []
    for href, label, sub in NAV:
        if sub:
            subs = ''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in sub)
            items.append(f'<li class="has-dropdown"><a href="{href}">{label} {ic("caret", "caret")}</a><ul class="dropdown">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}">{label}</a></li>')
    items.append(f'<li><a href="contact.html" class="btn btn-primary btn-sm nav-cta">Get a Quote {ic("arrow")}</a></li>')
    return f'''<div class="topbar"><div class="container">
  <div class="tb-group">
    <a href="tel:{PHONE1_T}">{ic("phone")} {PHONE1}</a>
    <a class="tb-hide" href="mailto:{EMAIL}">{ic("mail")} {EMAIL}</a>
  </div>
  <div class="tb-group tb-hide">
    <span>{ic("clock")} Mon – Sat, 9:30 AM – 6:30 PM</span>
    <span>{ic("pin")} Faridabad, Delhi NCR</span>
  </div>
</div></div>
<header class="site-header"><div class="container nav">
  {BRAND}
  <button class="menu-toggle" aria-label="Open menu" aria-expanded="false">{ic("menu")}</button>
  <ul class="nav-links">{''.join(items)}</ul>
</div></header>
<main id="main">
'''

def footer():
    svc = ''.join(f'<li><a href="services.html#{s[0]}">{s[3]}</a></li>' for s in SERVICES[:7])
    return f'''</main>
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-about">
      {BRAND}
      <p>Accurate and precise survey, mapping and geospatial solutions for the infrastructure sector. Technology blended with hard work, since {FOUNDED}.</p>
      <div class="socials">
        <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn">{ic("li")}</a>
        <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{ic("fb")}</a>
        <a href="{TW}" target="_blank" rel="noopener" aria-label="X (Twitter)">{ic("x")}</a>
        <a href="mailto:{EMAIL}" aria-label="Email">{ic("mail")}</a>
      </div>
    </div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="about.html">About Us</a></li>
      <li><a href="industries.html">Industries</a></li>
      <li><a href="projects.html">Key Projects</a></li>
      <li><a href="clients.html">Clientele</a></li>
      <li><a href="contact.html">Contact Us</a></li>
    </ul></div>
    <div><h4>Head Office</h4><ul class="footer-contact">
      <li>{ic("pin")}<span>{ADDRESS}</span></li>
      <li>{ic("phone")}<span><a href="tel:{PHONE1_T}">{PHONE1}</a><br><a href="tel:{PHONE2_T}">{PHONE2}</a></span></li>
      <li>{ic("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul></div>
  </div>
  <div class="container footer-bottom">
    <span>© <span data-year>2026</span> ARK Services Pvt. Ltd. All rights reserved.</span>
    <span>Established {FOUNDED} · Technology blended with Hard work</span>
  </div>
</footer>
<button class="to-top" aria-label="Back to top">{ic("up")}</button>
<script src="assets/js/main.js?v={ver('assets/js/main.js')}" defer></script>
</body>
</html>
'''

def page_hero(title, intro, crumb, image):
    return f'''<section class="page-hero"><div class="bg">{img(image, "", 1800, eager=True)}</div>
  <div class="container reveal">
    <div class="breadcrumb"><a href="index.html">Home</a><span class="sep">/</span><span>{crumb}</span></div>
    <h1>{title}</h1>
    <p>{intro}</p>
  </div>
</section>'''

def cta(image='road_trees'):
    return f'''<section class="section" style="padding-top:0"><div class="container">
  <div class="cta reveal">{img(image, "", 1800)}
    <div>
      <div class="eyebrow" style="color:#ff8f8f">Start your project</div>
      <h2>Planning a project? Let’s survey it right.</h2>
      <p>Tell us about your site, scope and timelines. Our team will come back with a clear proposal and estimate.</p>
    </div>
    <div class="hero-actions">
      <a href="contact.html" class="btn btn-primary">Request a Proposal {ic("arrow")}</a>
      <a href="tel:{PHONE1_T}" class="btn btn-ghost">{ic("phone")} {PHONE1}</a>
    </div>
  </div>
</div></section>'''

def short(text):
    return text.split(', giving')[0].split(', capturing')[0].split(', reducing')[0].split('. Ideal')[0].rstrip('.') + '.'

def service_cards(items):
    out = []
    for i, s in enumerate(items):
        out.append(f'''<a href="services.html#{s[0]}" class="s-card reveal d{i % 3}">
      <div class="media"><div class="clip">{img(s[2], "", 800)}</div><div class="badge">{ic(s[1])}</div></div>
      <div class="body"><h3>{s[3]}</h3><p>{short(s[4])}</p><span class="link-arrow">Learn more {ic("arrow")}</span></div></a>''')
    return ''.join(out)

def tiles(items):
    return ''.join(f'<div class="tile {c} reveal">{img(k, "", 1000 if c else 700)}<h3>{t}</h3><p>{d}</p></div>' for k, t, d, c in items)

def initials(name):
    parts = [p for p in name.replace('.', ' ').split() if p]
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else '')).upper()

def marquee():
    words = ''.join(f'<span class="mq-logo"><img src="assets/img/clients/{c[2]}.png" alt="{c[1]}"></span>' if c[2] else f'<span class="logo-word">{c[0]}</span>' for c in CLIENTS)
    return f'<div class="marquee"><div class="marquee-track">{words}{words}</div></div>'

# Home hero: rotating photos of the work, each with a slow zoom
HERO_SLIDES = [
    ('drone', 'Drone (UAV) Surveys', 'Survey drone in flight over forest', 'right'),
    ('surveyor_tripod', 'DGPS / GNSS Control', 'GNSS receiver on a tripod in an open field', 'flip'),
    ('river', 'Hydrographic &amp; Bathymetric Surveys', 'Aerial view of a winding river', ''),
    ('crane_tripod', 'Construction &amp; Structural Surveys', 'Survey instrument on a tripod beside a construction crane', 'flip'),
]
def hero_slides():
    figs, tags = [], []
    for i, (k, label, alt, cls) in enumerate(HERO_SLIDES):
        figs.append(f'<figure class="hs {cls}" style="--i:{i}">{img(k, alt, 2000, eager=(i == 0))}</figure>')
        tags.append(f'<span class="hs" style="--i:{i}"><i class="hs-dot"></i>{label}</span>')
    return '\n    '.join(figs) + '</div>\n  <div class="hero-tags" aria-hidden="true">' + ''.join(tags)

# ---------------------------------------------------------------- pages
def index():
    return head('ARK Services Pvt. Ltd. | Survey, Mapping & Geospatial Solutions',
                'ARK Services Pvt. Ltd. provides accurate land surveying, DGPS, drone, LiDAR, GPR, bathymetry, GIS and remote sensing services for infrastructure projects across India and abroad.') + header() + f'''
<section class="hero">
  <div class="hero-bg">{hero_slides()}</div>
  <div class="container">
    <div class="hero-content reveal">
      <div class="eyebrow">Survey · Mapping · Geospatial</div>
      <h1>Precision data for <span class="hl">India’s infrastructure</span></h1>
      <p class="lead">For over <span data-years>{YRS}</span> years, ARK Services has delivered accurate, survey-grade data for railways, highways, metros, power, water and mining projects, combining state-of-the-art technology with deep field expertise.</p>
      <div class="hero-actions">
        <a href="services.html" class="btn btn-primary">Explore Our Services {ic("arrow")}</a>
        <a href="contact.html" class="btn btn-ghost">Talk to an Expert</a>
      </div>
      <div class="hero-trust">
        <span>{ic("shield")} Survey-grade accuracy</span>
        <span>{ic("award")} Ex-RITES &amp; Survey of India experts</span>
        <span>{ic("globe")} India &amp; international</span>
      </div>
    </div>
  </div>
</section>

<section class="statbar"><div class="container">
  <div class="inner reveal">
    <div class="stat"><div class="s-ic">{ic("award")}</div><div><b><span data-count="{YRS}" data-years>{YRS}</span>+</b><small>Years of experience</small></div></div>
    <div class="stat"><div class="s-ic">{ic("map")}</div><div><b><span data-count="1500">1,500</span>+</b><small>Projects completed</small></div></div>
    <div class="stat"><div class="s-ic">{ic("users")}</div><div><b><span data-count="500">500</span>+</b><small>Happy clients</small></div></div>
    <div class="stat"><div class="s-ic">{ic("shield")}</div><div><b><span data-count="10">10</span>+</b><small>Empanelments</small></div></div>
  </div>
</div></section>

<section class="trusted"><div class="container">
  <p class="trusted-label">Trusted by India’s leading organisations</p>
  {marquee()}
</div></section>

<section class="section"><div class="container split">
  <div class="collage reveal">
    <div class="img-main">{img("forest_surveyor", "Surveyor with GNSS equipment in the field", 900)}</div>
    <div class="img-sub">{img("drone3", "Survey drone in flight", 700)}</div>
    <div class="exp"><b><span data-years>{YRS}</span>+</b><span>Years of<br>experience</span></div>
  </div>
  <div class="reveal d1">
    <div class="eyebrow">Welcome to ARK Services</div>
    <h2>Accurate &amp; precise surveying services of the highest quality</h2>
    <p class="lead-text">ARK Services Pvt. Ltd. provides complete Survey &amp; Mapping solutions for the infrastructure sector, using state-of-the-art technology backed by more than <span data-years>{YRS}</span> years in the industry, since {FOUNDED}.</p>
    <p>Our experts work with the latest equipment, including multi-frequency DGPS, digital echo-sounders, electronic total stations, GIS and satellite image processing. The result is innovative, solutions-oriented consulting that anticipates the changing needs of our clients.</p>
    <ul class="feature-list">
      <li>{ic("check")} Multi-frequency DGPS &amp; Total Stations</li>
      <li>{ic("check")} Drone, LiDAR &amp; photogrammetry</li>
      <li>{ic("check")} GPR &amp; bathymetric surveys</li>
      <li>{ic("check")} GIS, remote sensing &amp; WebGIS</li>
    </ul>
    <div class="sign">
      <a href="about.html" class="btn btn-dark">More About Us {ic("arrow")}</a>
    </div>
  </div>
</div></section>

<section class="section bg-2"><div class="container">
  <div class="section-head row reveal">
    <div><div class="eyebrow">What We Do</div><h2>End-to-end survey &amp; geospatial services</h2>
    <p>From the first control point to the final GIS database: one experienced team for every stage of your project.</p></div>
    <a href="services.html" class="btn btn-dark">All Services {ic("arrow")}</a>
  </div>
  <div class="grid grid-3">{service_cards([SERVICES[i] for i in (0, 2, 3, 7, 8, 9)])}</div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head row reveal">
    <div><div class="eyebrow">Industries</div><h2>Trusted across the infrastructure spectrum</h2>
    <p>Our survey data underpins projects in transport, energy, water, mining and urban development.</p></div>
    <a href="industries.html" class="btn btn-dark">All Industries {ic("arrow")}</a>
  </div>
  <div class="bento">{tiles(TILES[:10])}</div>
</div></section>

<section class="section bg-2"><div class="container why">
  <div class="why-img reveal">{img("yellow_inst", "Surveying instrument on site", 1000)}
    <div class="quote"><b>Our commitment</b>To provide quality services that exceed our clients’ expectations, and to grow with and through people.</div>
  </div>
  <div class="reveal d1">
    <div class="eyebrow">Key to Success</div>
    <h2>Why clients choose ARK Services</h2>
    <p>We deliver high-quality services, have a proven track record and stay committed to the success of every assignment we undertake.</p>
    <div class="why-list">
      <div class="why-item"><div class="ic">{ic("cpu")}</div><div><h3>Technology</h3><p>Ongoing training and development across every aspect of our work, so we always meet client requirements with the latest tools.</p></div></div>
      <div class="why-item"><div class="ic">{ic("zap")}</div><div><h3>Teamwork</h3><p>We respond to client requirements quickly and efficiently, with a full range of integrated services under one roof.</p></div></div>
      <div class="why-item"><div class="ic">{ic("award")}</div><div><h3>Experts</h3><p>Highly qualified professionals, including former RITES and Survey of India officers, each fully competent in their field.</p></div></div>
    </div>
  </div>
</div></section>

<section class="section bg-navy"><div class="container">
  <div class="section-head center reveal"><div class="eyebrow">How We Work</div><h2>A proven, quality-driven process</h2>
  <p style="color:#a9b9cc">Every assignment follows the same disciplined path, from first conversation to final deliverable.</p></div>
  <div class="process">
    <div class="step reveal"><div class="dot">01</div><h3>Understand</h3><p>We study your project, site conditions, accuracy needs and deadlines.</p></div>
    <div class="step reveal d1"><div class="dot">02</div><h3>Plan</h3><p>We choose the right mix of ground, aerial or subsurface technology and design the control framework.</p></div>
    <div class="step reveal d2"><div class="dot">03</div><h3>Capture</h3><p>Experienced field teams collect data with calibrated, state-of-the-art equipment.</p></div>
    <div class="step reveal d3"><div class="dot">04</div><h3>Deliver</h3><p>Processed, quality-checked drawings, models and GIS data, on schedule.</p></div>
  </div>
</div></section>

<div style="height:clamp(4.5rem,9vw,7.5rem)"></div>
''' + cta() + footer()

def about():
    return head('About Us | ARK Services Pvt. Ltd.', 'Learn about ARK Services Pvt. Ltd.: our vision, mission and quality commitment in survey, mapping and design.') + header() + page_hero('About ARK Services', 'A survey and mapping company built on technology, hard work and the experience of some of India’s most seasoned professionals.', 'About', 'workers') + f'''
<section class="section" id="overview"><div class="container split">
  <div class="reveal">
    <div class="eyebrow">Company Overview</div>
    <h2>Technology blended with hard work</h2>
    <p class="lead-text">ARK Services provides solutions for all Survey &amp; Mapping services in the infrastructure sector, using state-of-the-art technology and more than <span data-years>{YRS}</span> years of industry experience. Established in {FOUNDED}.</p>
    <p>Our experts have extensive experience of the survey industry using the latest equipment: multi-frequency DGPS, digital echo-sounders, electronic total stations, GIS software, satellite image processing and related software.</p>
    <p>Headquartered in Faridabad (Delhi NCR), we serve government bodies, public-sector undertakings and leading EPC contractors across India and internationally.</p>
    <ul class="feature-list">
      <li>{ic("check")} <span data-years>{YRS}</span>+ years in survey &amp; mapping</li>
      <li>{ic("check")} 20+ experts &amp; division heads</li>
      <li>{ic("check")} Government, PSU &amp; EPC clients</li>
      <li>{ic("check")} Projects in India &amp; abroad</li>
    </ul>
  </div>
  <div class="collage reveal d1">
    <div class="img-main">{img("total_station", "Total station survey instrument", 900)}</div>
    <div class="img-sub">{img("map_meeting", "Engineers reviewing a survey map", 700)}</div>
    <div class="exp"><b>20+</b><span>Key<br>experts</span></div>
  </div>
</div></section>

<section class="section bg-2" id="vision"><div class="container">
  <div class="section-head center reveal"><div class="eyebrow">What Drives Us</div><h2>Vision, Mission &amp; Quality</h2></div>
  <div class="values reveal">
    <div class="value"><div class="ic">{ic("eye")}</div><h3>Vision</h3><p>To become a leading Survey &amp; Mapping company through optimisation of available skills, technology and resources.</p></div>
    <div class="value dark"><div class="ic">{ic("target")}</div><h3>Mission</h3><p>To provide the best services to our clients by pooling the resources, expertise and experience of world-renowned professionals.</p></div>
    <div class="value"><div class="ic">{ic("shield")}</div><h3>Quality</h3><p>To achieve customer delight by providing quality services in stipulated time, leading to complete client satisfaction.</p></div>
  </div>
</div></section>

<section class="section"><div class="container why">
  <div class="reveal">
    <div class="eyebrow">Our Goals</div>
    <h2>Built around our clients’ challenges</h2>
    <div class="why-list">
      <div class="why-item"><div class="ic">{ic("users")}</div><div><h3>A motivated organisation</h3><p>To build and sustain an efficient, competent and motivated organisation.</p></div></div>
      <div class="why-item"><div class="ic">{ic("cpu")}</div><div><h3>Advancing technology</h3><p>To explore advancements in technology and deliver complete solutions to our clients’ problems.</p></div></div>
      <div class="why-item"><div class="ic">{ic("target")}</div><div><h3>Client-centred</h3><p>To build an organisation that revolves around the problems our clients face, and provide optimal solutions.</p></div></div>
    </div>
  </div>
  <div class="why-img reveal d1">{img("surveyor_tripod", "Survey tripod in an open field", 1000)}
    <div class="quote"><b>Our commitment</b>To provide quality services that exceed our clients’ expectations, and to grow with and through people.</div>
  </div>
</div></section>

''' + cta() + footer()

def services():
    nav = ''.join(f'<a href="#{s[0]}">{s[3]}</a>' for s in SERVICES)
    body = ''.join(f'''<article class="svc reveal" id="{s[0]}">
      <div class="media">{img(s[2], "", 900)}<div class="badge">{ic(s[1])}</div></div>
      <div class="txt"><span class="num">SERVICE {i + 1:02d}</span><h2>{s[3]}</h2><p>{s[4]}</p>
      <ul class="deliverables">{"".join(f"<li>{ic('tick')}{d}</li>" for d in s[5])}</ul></div>
    </article>''' for i, s in enumerate(SERVICES))
    return head('Services | ARK Services Pvt. Ltd.', 'Topographic surveys, DGPS control, drone and LiDAR mapping, photogrammetry, remote sensing, GIS, GPR, bathymetry, railway and highway design, and pre-bid estimation.') + header() + page_hero('Our Services', 'A complete suite of ground, aerial, underwater and subsurface survey services, plus the GIS, design and IT expertise to turn data into decisions.', 'Services', 'total_station') + f'''
<section class="section bg-2"><div class="container svc-layout">
  <nav class="svc-nav" aria-label="Services"><h4>Our services</h4>{nav}</nav>
  <div>{body}</div>
</div></section>
<div class="bg-2" style="padding-bottom:1px">''' + cta() + '</div>' + footer()

def industries():
    focus = [
     ('rail', 'Transport Infrastructure', 'Railways, bullet train, metro, highways, bridges and tunnels.', ['Alignment &amp; corridor surveys', 'Design &amp; estimation support', 'Utility detection with GPR']),
     ('bolt', 'Power &amp; Energy', 'Thermal, hydroelectric, transmission lines, oil &amp; gas and pipelines.', ['Route &amp; plant-site surveys', 'Tower spotting &amp; profiles', 'Verticality of chimneys &amp; towers']),
     ('lake', 'Water Resources', 'Dams, rivers, canals, lakes, reservoirs, ports and harbours.', ['Bathymetric &amp; hydrographic surveys', 'Reservoir capacity studies', 'Catchment mapping']),
     ('pick', 'Mining &amp; Minerals', 'Open-cast mines, quarries and mineral exploration areas.', ['Drone volumetrics', 'Pit &amp; dump surveys', 'Lease-boundary mapping']),
     ('city', 'Urban &amp; Smart Cities', 'Development authorities, municipal bodies and real estate.', ['Large-scale base maps', 'Utility &amp; property GIS', 'WebGIS portals']),
     ('leaf', 'Agriculture &amp; Natural Resources', 'Land, forests, agriculture and environmental planning.', ['Satellite land-use mapping', 'Change detection', 'Resource inventories']),
    ]
    cards = ''.join(f'<div class="i-card reveal d{i % 3}"><div class="ic">{ic(a)}</div><h3>{b}</h3><p>{c}</p><ul>{"".join(f"<li>{x}</li>" for x in d)}</ul></div>' for i, (a, b, c, d) in enumerate(focus))
    chips = ''.join(f'<span class="chip">{ic("tick")}{a}</span>' for a in ALL_AREAS)
    t = list(TILES)
    return head('Industries | ARK Services Pvt. Ltd.', 'ARK Services supports railways, highways, metros, power, oil & gas, mining, water resources, urban development, telecom and more with accurate survey and geospatial data.') + header() + page_hero('Industries We Serve', 'Accurate geospatial data is the starting point for every successful infrastructure project. Here’s where our work makes a difference.', 'Industries', 'freeway') + f'''
<section class="section"><div class="container">
  <div class="section-head center reveal"><div class="eyebrow">Areas of Application</div><h2>Sectors we work in</h2></div>
  <div class="bento">{tiles(t)}</div>
  <div class="chips reveal" style="justify-content:center;margin-top:3rem">{chips}</div>
</div></section>
<section class="section bg-2"><div class="container">
  <div class="section-head center reveal"><div class="eyebrow">Focus Sectors</div><h2>How we help key industries</h2></div>
  <div class="grid grid-3">{cards}</div>
</div></section>
<div class="bg-2" style="padding-bottom:1px">''' + cta('interchange') + '</div>' + footer()

def projects():
    chips = ''.join(f'<a href="#{p[0]}" class="pchip">{ic(p[1])}{p[3]} <em>{len(p[5])}</em></a>' for p in PROJECTS)
    cats = ''.join(f"""<article class="pcat reveal" id="{p[0]}">
      <div class="pcat-media">{img(p[2], "", 900)}<div class="pcat-cap"><span class="pcat-ic">{ic(p[1])}</span><span class="tag">CATEGORY {i + 1:02d}</span><h2>{p[3]}</h2><p>{p[4]}</p></div></div>
      <ol class="plist">{"".join(f'<li><span class="pn">{j + 1:02d}</span><div><p>{t}</p><span class="ploc">{ic("pin")}{loc}</span></div></li>' for j, (t, loc) in enumerate(p[5]))}</ol>
    </article>""" for i, p in enumerate(PROJECTS))
    return head('Key Projects | ARK Services Pvt. Ltd.', 'Key projects of ARK Services: Mumbai – Ahmedabad Bullet Train, metro rail surveys, assignments in Nepal, Bhutan and Burkina Faso, GPR utility mapping, drone/LiDAR/GIS mapping and pre-bid survey works.') + header() + page_hero('Key Projects', 'Since its inception ARK has completed thousands of survey assignments. Here is the most prestigious work in each category.', 'Key Projects', 'bridge_build') + f"""
<section class="section"><div class="container">
  <div class="phigh reveal">
    <div><b>India’s first Bullet Train</b><span>Mumbai – Ahmedabad High-Speed Rail Corridor</span></div>
    <div><b>4+ countries</b><span>Nepal, Bhutan, Myanmar &amp; Africa</span></div>
    <div><b>24 states / UTs</b><span>Projects across India</span></div>
  </div>
  <nav class="pchips reveal" aria-label="Project categories">{chips}</nav>
  {cats}
</div></section>
""" + cta('rail_yard') + footer()

def clients():
    tiles_ = ''.join(f'<div class="client reveal" title="{b}"><img src="assets/img/clients/{l}.png" alt="{b}" loading="lazy"></div>' if l else f'<div class="client reveal"><b>{a}</b><small>{b}</small></div>' for a, b, l in CLIENTS)
    return head('Clientele | ARK Services Pvt. Ltd.', 'ARK Services is trusted by leading organisations including RITES, NHSRCL, NTPC, IRCON, AECOM, L&T, SAIL, Indian Oil, Tata Steel, GMR, Kalpataru, SMEC, DLF, DDA and HUDA.') + header() + page_hero('Our Clientele', 'We are proud to work with central and state government bodies, PSUs and India’s foremost EPC and infrastructure companies.', 'Clientele', 'intersection') + f'''
<section class="section"><div class="container">
  <div class="section-head center reveal"><div class="eyebrow">Trusted Partners</div><h2>Organisations we’ve worked with</h2></div>
  <div class="clients">{tiles_}</div>
</div></section>
<section class="section bg-2"><div class="container">
  <div class="grid grid-3">
    <div class="i-card reveal"><div class="ic">{ic("building")}</div><h3>Government &amp; PSUs</h3><p>RITES, NHSRCL, NTPC, IRCON, SAIL, Indian Oil, WAPCOS, EPI, DDA, HUDA and other public bodies.</p></div>
    <div class="i-card reveal d1"><div class="ic">{ic("tripod")}</div><h3>EPC &amp; Developers</h3><p>L&amp;T, Tata Steel, GMR, Kalpataru, IL&amp;FS, NCC, Punj Lloyd, Jaypee, Dilip Buildcon, DLF and more.</p></div>
    <div class="i-card reveal d2"><div class="ic">{ic("globe")}</div><h3>Consultants &amp; International</h3><p>AECOM, SMEC, Scott Wilson, TCS and MapmyIndia, plus assignments delivered outside India.</p></div>
  </div>
</div></section>
<div class="bg-2" style="padding-bottom:1px">''' + cta() + '</div>' + footer()

def contact():
    opts = ''.join(f'<option>{s[3].replace("&amp;", "&")}</option>' for s in SERVICES)
    q = 'A-1693+Mandir+Marg+Greenfields+Faridabad+Haryana+121003'
    return head('Contact Us | ARK Services Pvt. Ltd.', 'Contact ARK Services Pvt. Ltd., Faridabad, Haryana. Call +91 80108 56540 or email contact@ark-services.com for survey and mapping enquiries.') + header() + page_hero('Contact Us', 'Have a project in mind? Share the details and our team will get back to you with a proposal.', 'Contact', 'city') + f'''
<section class="section bg-2"><div class="container contact-grid">
  <div class="reveal">
    <div class="eyebrow">Get in Touch</div>
    <h2>Let’s talk about your project</h2>
    <p>Whether you need a quick pre-bid survey or a complete corridor mapping programme, we’re ready to help.</p>
    <div class="contact-cards">
      <div class="c-card"><div class="ic">{ic("pin")}</div><div><h3>Head Office</h3><p>{ADDRESS}</p></div></div>
      <div class="c-card"><div class="ic">{ic("phone")}</div><div><h3>Phone</h3><p><a href="tel:{PHONE1_T}">{PHONE1}</a> · <a href="tel:{PHONE2_T}">{PHONE2}</a></p></div></div>
      <div class="c-card"><div class="ic">{ic("mail")}</div><div><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>
      <div class="c-card"><div class="ic">{ic("clock")}</div><div><h3>Office Hours</h3><p>Monday – Saturday, 9:30 AM – 6:30 PM</p></div></div>
    </div>
  </div>
  <div class="form-card reveal d1">
    <h2>Send us an enquiry</h2>
    <p style="margin-bottom:1.6rem">We usually respond within one working day.</p>
    <form id="enquiry-form">
      <div class="form-row">
        <div class="field"><label for="f-name">Full name *</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      </div>
      <div class="field"><label for="f-service">Service required</label><select id="f-service" name="service"><option value="">Select a service</option>{opts}<option>Other</option></select></div>
      <div class="field"><label for="f-msg">Project details *</label><textarea id="f-msg" name="message" required placeholder="Location, area or length, scope, timelines…"></textarea></div>
      <button type="submit" class="btn btn-primary">Send Enquiry {ic("arrow")}</button>
      <p class="form-note">Submitting opens your email app with the enquiry ready to send to {EMAIL}.</p>
      <div class="form-success" role="status">Thank you! Your email app should now be open. Just press send.</div>
    </form>
  </div>
</div>
<div class="container"><div class="map reveal"><iframe title="ARK Services office location" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={q}&amp;z=15&amp;output=embed"></iframe></div></div>
</section>
''' + footer()

def notfound():
    return head('Page Not Found | ARK Services Pvt. Ltd.', 'Page not found') + header() + f'''
<section class="page-hero" style="padding:8rem 0;text-align:center"><div class="bg">{img("terrain", "", 1800, eager=True)}</div>
  <div class="container">
    <div class="eyebrow" style="color:#ff8f8f">Error 404</div>
    <h1>This point is off the map</h1>
    <p style="margin:0 auto 2rem">The page you’re looking for doesn’t exist or has moved.</p>
    <a href="index.html" class="btn btn-primary">Back to Home {ic("arrow")}</a>
  </div>
</section>''' + footer()

PAGES = {'index.html': index, 'about.html': about, 'services.html': services, 'industries.html': industries,
         'projects.html': projects, 'clients.html': clients, 'contact.html': contact, '404.html': notfound}

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'assets/img'), exist_ok=True)
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(fn())
    # Favicon: the logo on a square canvas
    vb = LOGO_MARK.split('viewBox="', 1)[1].split('"', 1)[0].split()
    x, y, w, h = map(float, vb); side = max(w, h)
    fav = LOGO_MARK.replace('viewBox="%s"' % ' '.join(vb), 'viewBox="%.2f %.2f %.2f %.2f"' % (x - (side - w) / 2, y - (side - h) / 2, side, side))
    with open(os.path.join(OUT, 'assets/img/favicon.svg'), 'w') as f:
        f.write(fav)
    print('built', ', '.join(PAGES))
