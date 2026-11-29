# data29.py — the 29 November 2026 stories for the front page.
# Every story below either happened on Sun 29 Nov 2026, was first
# reported on 29 Nov 2026 by its outlet's own dating, or is an event
# scheduled for that day. Saturday's news is NOT carried; it is named
# in the DATE CHECK box on the image instead.
# Regions: Europe, Asia-Pacific, Middle East, Americas, Africa,
# Oceania, Global. Taxonomy: CONFIRMED / OFFICIAL / REPORTED / CLAIM.

PANELS = [
    {
        "num": 1, "region": "Europe", "kicker": "SPAIN · EUROPE",
        "chip": "CONFIRMED", "source": "Reuters · BBC",
        "headline": "SPAIN VOTES AS THE RIGHT EYES POWER",
        "body": "Spaniards vote today in a snap election: 38.7m eligible, 350 seats, 176 for a majority. Polls put the People's Party ahead; with Vox it could win a majority — and put the far right in national government for the first time since Franco.",
    },
    {
        "num": 2, "region": "Europe", "kicker": "DAVIS CUP · EUROPE",
        "chip": "CONFIRMED", "source": "ATP · Reuters",
        "headline": "SPAIN FACE ITALY FOR THE CUP",
        "body": "The final is today in Bologna, a rematch of last year's decider, won by Italy. Alcaraz and Jodar beat Britain 2–0 on Saturday; Italy chase a fourth straight title without Sinner.",
    },
    {
        "num": 3, "region": "Oceania", "kicker": "CRICKET · OCEANIA",
        "chip": "CONFIRMED", "source": "ESPNcricinfo · ICC",
        "headline": "JUREL'S FIFTY KEEPS INDIA ALIVE",
        "body": "On day three in Christchurch, India reach 204 for 8 after resuming 116 for 6. Jurel's second straight fifty leads the fightback; India still trail by 152.",
    },
    {
        "num": 4, "region": "Europe", "kicker": "CHESS · EUROPE",
        "chip": "CONFIRMED", "source": "FIDE · Chess.com",
        "headline": "GAME 5: STILL ALL SQUARE AT 2–2",
        "body": "Sindarov has White today in Geneva, 15:00 CET, after four draws. First to 7.5 points in 14 games takes the $2.5m world title.",
    },
    {
        "num": 5, "region": "Middle East", "kicker": "ISRAEL · MIDDLE EAST",
        "chip": "REPORTED", "source": "Reuters · BBC",
        "headline": "NETANYAHU, EISENKOT TO TALK TODAY",
        "body": "The two leaders meet today after Netanyahu offered Eisenkot first turn as PM in a rotation deal. Eisenkot's mandate to form a government runs to 6 December.",
    },
    {
        "num": 6, "region": "Europe", "kicker": "UKRAINE · EUROPE",
        "chip": "REPORTED", "source": "NYT",
        "headline": "UKRAINE'S DEEP STRIKES GROW",
        "body": "Kyiv's long-range strikes are growing in scale and scope \u201cacross Russia and beyond\u201d, the NYT reports — a campaign aimed at Moscow's war machine far from the front.",
    },
    {
        "num": 7, "region": "Europe", "kicker": "FRANCE · EUROPE",
        "chip": "REPORTED", "source": "NYT",
        "headline": "FAR-RIGHT VIGILANTES INFLAME UNREST",
        "body": "Far-right vigilante groups have inflamed France's unrest, officials tell the NYT, as street tensions spread beyond the protests that sparked them.",
    },
    {
        "num": 8, "region": "Americas", "kicker": "BRAZIL · AMERICAS",
        "chip": "REPORTED", "source": "NYT",
        "headline": "BRAZILIANS DUPED TO FIGHT FOR RUSSIA",
        "body": "Lured by high salaries, some Brazilians were duped into fighting for Russia.",
    },
    {
        "num": 9, "region": "Middle East", "kicker": "SYRIA · MIDDLE EAST",
        "chip": "REPORTED", "source": "NYT",
        "headline": "FREED FROM PRISON, STILL TRAPPED",
        "body": "Freed from a notorious Syrian prison, survivors stay trapped by its terror, the NYT reports.",
    },
    {
        "num": 10, "region": "Americas", "kicker": "VENEZUELA · AMERICAS",
        "chip": "REPORTED", "source": "Analysis",
        "headline": "ELEVEN MONTHS ON, CARACAS BENDS",
        "body": "Eleven months on, Caracas outreach to Washington is called capitulation.",
    },
    {
        "num": 11, "region": "Asia-Pacific", "kicker": "INDIA · ASIA",
        "chip": "REPORTED", "source": "NDTV",
        "headline": "DMK BACKS DELIMITATION BILL",
        "body": "The DMK backs the Delimitation Bill, NDTV reports; the seats of 97 MPs change.",
    },
    {
        "num": 12, "region": "Europe", "kicker": "UK · EUROPE",
        "chip": "CONFIRMED", "source": "BBC",
        "headline": "CATHERINE'S CANCER FILM AIRS TONIGHT",
        "body": "She speaks about her cancer diagnosis in \u201cHeal\u201d, a 30-minute BBC film on BBC One tonight.",
    },
]

# Briefs: bold lead-in + one short sentence. Each must fit two lines
# at 10px in a 180px column; the renderer enforces it and fails loudly.
BRIEFS = [
    ("SPAIN", "Polls 09:00–20:00 CET; 38.7m eligible; Senate too.", "Europe"),
    ("SPAIN", "Sánchez called the snap vote by royal decree in October.", "Europe"),
    ("SPAIN", "Young voters tell the BBC about housing before the vote.", "Europe"),
    ("SPAIN", "Feijóo would lead a right government; Vox would enter it.", "Europe"),
    ("DAVIS CUP", "Italy chase a fourth straight title, first since the 1970s.", "Europe"),
    ("DAVIS CUP", "Likely singles: Musetti v Jodar, Cobolli v Alcaraz.", "Europe"),
    ("DAVIS CUP", "Alcaraz rides a 15-match streak; Ferrer's last tie.", "Europe"),
    ("CHESS", "First to 7.5 points; $2.5m fund, $200,000 per classical win.", "Europe"),
    ("CHESS", "Both players are 20; Gukesh defends his 2024 crown.", "Europe"),
    ("CHESS", "Sindarov won the Candidates unbeaten in Cyprus.", "Europe"),
    ("CRICKET", "Pant passes Stokes as the top six-hitter in WTC history.", "Oceania"),
    ("CRICKET", "Series level 0–0; Christchurch decides it.", "Oceania"),
    ("ISRAEL", "Eisenkot's mandate runs to 6 Dec, extendable by 14 days.", "Middle East"),
    ("ISRAEL", "His bloc holds 48 seats; 61 are needed.", "Middle East"),
    ("ISRAEL", "Deals signed with the Democrats and Yisrael Beiteinu.", "Middle East"),
    ("ISRAEL", "The Knesset must restore the repealed rotation rule.", "Middle East"),
    ("HOUTHIS", "Riyadh airport attacks claimed; Saudi says downed.", "Middle East"),
    ("BUSINESS", "Pension funds must enter India's venture market.", "Asia-Pacific"),
    ("BUSINESS", "India is poised to gain from a global ship-recycling surge.", "Asia-Pacific"),
    ("INDIA", "The BJP hails women's quota and delimitation reforms.", "Asia-Pacific"),
    ("VENEZUELA", "Rodriguez hosted the US war secretary on 18 Nov.", "Americas"),
    ("VENEZUELA", "She praised a US oil accord as among the largest ever.", "Americas"),
    ("FOOTBALL", "Six games, led by Everton–Liverpool.", "Europe"),
    ("NFL", "Week 12's Sunday slate: 10 games, led by Seahawks–49ers.", "Americas"),
    ("SPAIN", "Postal voting is up 8.86% on 2019.", "Europe"),
    ("DAVIS CUP", "Spain's second straight final; Italy won last year.", "Europe"),
    ("ISRAEL", "Netanyahu says Likud won ~250,000 more votes.", "Middle East"),
    ("BITCOIN", "$59,315 at this paper's 00:30 UTC wires cutoff.", "Global"),
]

NUMBERS = [
    ("38.7m", "SPANISH VOTERS TODAY"),
    ("176", "SEATS FOR A MAJORITY"),
    ("204/8", "INDIA, DAY 3, TRAIL 152"),
    ("2–2", "GUKESH–SINDAROV"),
    ("$59,315", "BITCOIN AT CUTOFF"),
    ("15", "ALCARAZ WIN STREAK"),
]

# Sunday's clock, UTC. All five are scheduled times; results land after
# this paper went to press, so the strip is a schedule, not results.
TIMELINE = [
    ("08:00", "Spain polls open", "09:00 CET"),
    ("12:00", "Merseyside derby", "Everton–Liverpool"),
    ("14:00", "Davis Cup final", "Chess game 5"),
    ("16:30", "Arsenal–Man City", "title-race clash"),
    ("19:00", "Spain polls close", "20:00 CET"),
]

REGIONS = ["Europe", "Asia-Pacific", "Middle East", "Americas", "Africa", "Oceania", "Global"]

DATE_CHECK_1 = ("DATE CHECK — Sun 29 Nov 2026, wires 00:30 UTC. Left out (yesterday's paper): "
                "Taiwan vote, NZ deadlock, Kunar, Myanmar wedding, Victoria, chess 4, MSF deaths, "
                "Germany budget, Mackenzie, NZ–India day 2.")
DATE_CHECK_2 = ("Also not carried — Saturday's news: Hormuz tanker claims, LA quake, DWP cyberattack, "
                "Marsa Virgo hijack, Nizhyn strikes, Albanese in Mexico, Macy's parade, Cloud One breach.")
SOURCES_LINE = ("Sources: Reuters, BBC, NYT, ATP, FIDE, ESPNcricinfo, NDTV, The Hindu · "
                "Drawn in code, no photos · p.1")
