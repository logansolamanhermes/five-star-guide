# 11 The Five-Star Scorecard


The same eight principles, the same weights, applied to all 26 cases. Now apply them to yourself.

Interactive scorecard — drag honestly

– / 100

Benchmarks from the study: Tomorrowland 95 · parkrun 93 · Hermès 90 · positive-case average 82.4 · Disney complexity 69 · Fyre 6. Scores are judgements, not measurements — score as your toughest customer would.

const P=[["One feeling",15,"Can you name the transformation in one word?"],["Threshold",10,"First 90 seconds designed?"],["Identity",15,"What does the customer become?"],["Designed friction",15,"Earned and visibly fair?"],["Sensory coherence",10,"One story across every sense and screen?"],["Recognition",10,"Seen by a person or a tribe?"],["Peak & ending",15,"A retold moment and a deliberate close?"],["Afterlife",10,"Alive between visits?"]];
const wrap=document.getElementById('sliders');
P.forEach((p,i)=>{wrap.innerHTML+=`${p[0]}${p[2]}3/5`});
function calc(){let t=0,weak=0,wv=9;P.forEach((p,i)=>{const v=+document.getElementById('s'+i).value;document.getElementById('v'+i).textContent=v+'/5';t+=v/5*p[1];if(v=90?"Five-star territory — now protect it from decay (§10).":t>=80?"Four-plus: memorable. One principle is holding you back.":t>=65?"Three-plus: pleasant and competent. Customers recommend if asked.":t>=45?"Reliable, forgettable. Start with the threshold and ending (§12).":"Fix operations and honesty before designing feelings (§10).";
document.getElementById('weakest').innerHTML="Weakest principle: "+P[weak][0]+" — "+P[weak][2]+" Start there; the playbook (§12) sequences the fixes.";}
P.forEach((p,i)=>document.getElementById('s'+i).oninput=calc);calc();


How to score honestly

Score delivered, not advertised. Fyre's brochure promised five stars (illustration, not a scored claim). Its delivered experience scores 6.
Score as the failing customer. Hermès through the eyes of the person who waited, hoped, and got nothing. Disney through the designated scroller.
Evidence or it didn't happen. A 5 needs a mechanism you can point to — a ritual, a system, a name — not an intention.
Re-score quarterly. Decay (USAA) is invisible in retention and obvious in principle scores, especially friction and recognition.

All 26 cases, ranked
CaseArchetype/100CaseArchetype/100
TomorrowlandEuphoria95Trader Joe'sParticipation/Discovery82
parkrunParticipation93DuolingoMastery-Play82
HermèsDesire90DreamforceParticipation82
WonderfruitParticipation89Mayo ClinicCare80
PatagoniaCare89Chick-fil-ACare80
CrossFitParticipation88Changi AirportSerenity79
LEGO HouseMastery-Play87Apple StoreMastery-Play77
AesopSerenity87GOV.UKCare75
Savannah BananasEuphoria/Participation87teamLab BorderlessParticipation73
AMANSerenity86USAA (decay, current)Care67
ChewyCare867-Eleven JapanCare71
HaidilaoCare84Disney complexityNegative69
Don Don DonkiEuphoria/Discovery68
Fyre FestivalNegative6
Read the table correctly: it ranks experience design against this framework, not business quality, profitability or virtue. Donki at 68 is a successful business with a deliberately narrow tribe. GOV.UK at 75 serves everyone, including people who never chose it — arguably the hardest job on the list.

