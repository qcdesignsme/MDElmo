import json, base64, sys, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
P=lambda *a: os.path.join(*a)
MC = "https://qcdesigns.me/p/022d282b"
PROTO = sys.argv[1] if len(sys.argv)>1 else "prototype/"
needs = [
 {"name":"User research and discovery","listPill":"Strong","panelPill":"Strong match",
  "title":"I research with the people who apply and the staff who review",
  "quote":"Plan and facilitate interviews, workshops, field observations, surveys, and usability research with applicants, licensees, businesses, Board staff, and other users; synthesize evidence into actionable findings.",
  "why":[["VA.gov","Co-ran concept testing of the VA mental health claim form with 9 Veterans, with safeguards: screening calls that named sensitive topics, optional recordings and breaks, few observers."],
         ["farmers.gov","Interviewed USDA field and program staff, the people who prepare applicants, to see the process from the reviewer's side."],
         ["Mentor Collective","Synthesized 14 studies with about 100 participants into journey maps, and ran four rounds of testing with 8 program managers, the staff who set up programs."]],
  "template":"flow0781"},
 {"name":"Service design and process mapping","listPill":"Strong","panelPill":"Strong match",
  "title":"I map the whole service, including the handoffs where it breaks",
  "buttons":[{"label":"Full case study","href":MC},{"label":"Interactive journey map","href":"https://qcdesignsme.github.io/mentorship-journey/"}],
  "quote":"Map end-to-end licensing journeys, personas, service blueprints, and current/future-state workflows across online, in-person, and staff-assisted channels; identify friction, handoffs and improvement opportunities.",
  "why":[["Mentor Collective","Mapped first-time journeys for mentors and mentees from recruitment to program end, across email, text, the web portal and staff support, covering thinking, feeling, pain points, touchpoints and improvements."],
         ["Mentor Collective","Point of failure: my analysis uncovered a widespread ghosting issue, so I created two more journeys for the ghosted mentor and the ghosting mentee."],
         ["farmers.gov","Found a staff-assisted bottleneck upstream: producers arrived at conservation visits unprepared, before any screen was involved."]],
  "embed":{"src":"https://qcdesignsme.github.io/mentorship-journey/","title":"Interactive mentorship journey map, Mentor Collective","poster":"img/journeys.jpg","posterAlt":"The first-year mentorship journey map for mentors and mentees, with a section on what happens when a relationship goes quiet","cap":"Live journey map built from 14 studies (~100 participants). Explore it here.","live":True,"pdf":"docs/mentorship-journey-map.pdf"}},
 {"name":"Interaction design and prototyping","listPill":"Strong","panelPill":"Strong match",
  "title":"I turn validated needs and business rules into prototypes, then test them",
  "buttons":[{"label":"Full case study","href":MC},{"label":"Interactive Prototype","href":PROTO}],
  "quote":"Translate validated user needs and business rules into mobile-first user flows, wireframes, mockups, accessible interfaces, and interactive prototypes; iterate designs through review and testing.",
  "why":[["Mentor Collective","Program managers worked in a legacy tool with 50%+ error rates. Testing showed they reuse tasks rather than create them, so I rebuilt the flow library-first: find, review, adjust, confirm."],
         ["VA.gov","Iterated the mental health claim flow across rounds of concept testing, from an informed-choice page to opt-outs at review."]],
  "embed":{"src":PROTO,"title":"Interactive prototype: Mentor Collective Add Task(s) flow, sample data","poster":"img/admin-flow.jpg","posterAlt":"Redesigned Add Task(s) flow: search, filters, a task table and a Selected Tasks panel","cap":"After: a library-first flow with clear steps and inline guidance. Try it here (sample data)."}},
 {"name":"Complex rules and regulated domains","listPill":"Strong","panelPill":"Strong match",
  "title":"I design where rules decide what people get",
  "quote":"Experience working with complex requirements or rules (e.g., permitting licensing, benefits, or other regulated domains).",
  "why":[["VA.gov","Disability benefits: worked on a claim form's optional sections and evidence routing, where Veterans feared skipping a section could cost them a fair rating."],
         ["farmers.gov","USDA conservation programs: proposed a step-by-step tool and simpler navigation (Fund, Manage, Conserve) for producers working through program requirements."]],
  "template":"plain"},
 {"name":"Design systems","listPill":"Strong","panelPill":"Strong match",
  "title":"Through user research, I evolve pattern libraries into design systems",
  "buttons":[{"label":"VA Design System","href":"https://design.va.gov/"}],
  "quote":"Experience implementing and/or working with design system.",
  "why":[["farmers.gov","Usability-tested the design system with 6 designers from 4 teams: 98% task completion and 6 recommendations, from navigation to a change log."],
         ["VA.gov","Tested VA multi-response patterns with Veterans and documented where each one breaks. Worked with accessibility staff so the pattern could be reused across VA."],
         ["This page","Built on the Maryland Web Design System color palette."]],
  "images":[{"src":"img/handoff.jpg","crop":True,"alt":"Required multi-page pattern user flow: introduction, questions, cancel, summary, edit and delete flows","cap":"VA multi-page pattern flow."}]},
 {"name":"AI-assisted prototypes and front-end code","listPill":"Strong","panelPill":"Strong match",
  "title":"I build working prototypes with AI tools and front-end code",
  "buttons":[{"label":"Interactive journey map","href":"https://qcdesignsme.github.io/mentorship-journey/"},{"label":"Interactive Prototype","href":PROTO}],
  "quote":"Experience building functional, interactive prototypes using AI-assisted design or development tools (e.g., Figma Make, Framer, Claude); familiarity with front-end code (HTML, CSS, JavaScript).",
  "why":[["This page","Built with Claude in HTML, CSS and JavaScript, from my own Figma file, and published on GitHub Pages."],
         ["Mentor Collective","Rebuilt the Add Task(s) flow as a working prototype and the journey map as an interactive, accessible page, both with Claude."],
         ["VA.gov","Used GitHub Copilot to find data inconsistencies, and taught teammates to use it."]]},
]
t = open(P(HERE,'template.html')).read()
t = t.replace('{{STAGE}}', open(P(HERE,'stage.html')).read())
t = t.replace('{{VA_DECK}}', 'https://docs.google.com/presentation/d/1PJMzhC_bHXLRla_EMOYpd7CS-TB2OLsN/edit?usp=sharing&amp;ouid=106767017034375755000&amp;rtpof=true&amp;sd=true').replace('{{VA_DECK_ATTR}}', '')
# every link to another site opens in a new tab, with a screen-reader hint
def _newtab(m):
    tag, inner = m.group(1), m.group(2)
    if 'target=' in tag: return m.group(0)
    return tag + ' target="_blank" rel="noopener">' + inner + '<span class="sr"> (opens in a new tab)</span></a>'
t = re.sub(r'(<a\b[^>]*\bhref="https?:[^"]*"[^>]*)>(.*?)</a>', _newtab, t, flags=re.S)
logos = json.load(open(P(HERE,'..','animation','logos.json')))
t = t.replace('{{LOGOS}}', json.dumps(logos))
t = t.replace('{{NEEDS}}', json.dumps(needs, ensure_ascii=False).replace('</', '<\\/'))
open(P(ROOT,'index.html'),'w').write(t)
# self-contained build: inline the images
s = t.replace('"pdf": "docs/','"pdf": "https://qcdesignsme.github.io/MDElmo/docs/').replace('"src": "prototype/"','"src": "https://qcdesignsme.github.io/MDElmo/prototype/"').replace('"href": "prototype/"','"href": "https://qcdesignsme.github.io/MDElmo/prototype/"')
for name in ['journeys','admin-flow','handoff','workflow']:
    b = base64.b64encode(open(P(ROOT,'img',f'{name}.jpg'),'rb').read()).decode()
    s = s.replace(f'img/{name}.jpg', 'data:image/jpeg;base64,'+b)
open(P(HERE,'qian-chen-maryland-elmo.html'),'w').write(s)
print(len(t)//1024, 'KB index;', len(s)//1024, 'KB self-contained')
