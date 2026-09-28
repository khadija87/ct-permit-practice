# -*- coding: utf-8 -*-
# Builds questions.json from an original question bank written from the
# Connecticut Driver's Manual (Revised March 2023). All wording below is
# original -- no phrasing reused from any prior source.
import json

Q = []
n = 0
def add(question, options, correct, explanation, section, page, sign=None):
    global n
    n += 1
    assert correct in options, f"Q{n}: correct letter not in options"
    assert len(options) == 4, f"Q{n}: needs 4 options"
    item = {
        "n": n,
        "question": question,
        "options": options,
        "correct": correct,
        "explanation": explanation,
        "source": {"section": section, "page": page},
    }
    if sign:
        item["sign"] = sign
    Q.append(item)

# ============================================================
# CHAPTER 1: OBTAINING A CONNECTICUT DRIVER'S LICENSE (~17 Qs)
# ============================================================
S1 = "Obtaining a Learner's Permit"

add("To apply for a Connecticut learner's permit, an applicant must be at least what age?",
    {"A": "15", "B": "16", "C": "17", "D": "18"}, "B",
    "You must be at least 16 years old to apply for a Connecticut learner's permit.",
    S1, 4)

add("What two tests must you pass to obtain a Connecticut learner's permit?",
    {"A": "A vision test and a 25-question knowledge test", "B": "A road test and a written essay", "C": "A hearing test and a reaction-time test", "D": "A parallel-parking test and a vision test"},
    "A",
    "You must pass both a vision test and a 25-question knowledge test to obtain a learner's permit.",
    S1, 4)

add("A Connecticut learner's permit expires when you get your license or how long after it is issued, whichever comes first?",
    {"A": "6 months", "B": "1 year", "C": "2 years", "D": "5 years"}, "C",
    "The permit is valid until you get your driver's license or for 2 years from the date it was issued, whichever happens first.",
    S1, 4)

add("How many questions are on the Connecticut learner's permit knowledge test, and how many must you answer correctly to pass?",
    {"A": "20 questions, need 15 correct", "B": "25 questions, need 20 correct", "C": "30 questions, need 24 correct", "D": "40 questions, need 30 correct"},
    "B",
    "The knowledge test consists of 25 questions, and you need 20 correct answers to pass.",
    S1, 5)

add("What is the minimum vision requirement to qualify for any class of Connecticut driver's license?",
    {"A": "20/20 in both eyes", "B": "20/40 with or without glasses or contacts", "C": "20/60 in the better eye only", "D": "There is no minimum vision requirement"},
    "B",
    "The minimum vision requirement for all license classes is at least 20/40, with or without glasses or contact lenses.",
    S1, 5)

add("Who must sit next to a learner's permit holder while they are practicing?",
    {"A": "Any adult passenger in the vehicle", "B": "A qualified instructor in the front passenger seat, alert and ready to take control", "C": "No one; the permit alone authorizes solo driving", "D": "A police officer only"},
    "B",
    "The person instructing a learner's permit holder must sit in the front passenger seat, stay alert, and be ready to take control of the vehicle.",
    S1, 5)

add("A 16- or 17-year-old learner's permit holder may only be accompanied in the vehicle by which of these?",
    {"A": "Any friend with a valid license", "B": "A licensed driving instructor, or a person at least 20 years old who has held a license 4+ consecutive years without suspension", "C": "Anyone as long as they wear a seatbelt", "D": "No passengers are ever allowed"},
    "B",
    "For the entire time a 16- or 17-year-old holds a learner's permit, passengers are limited to a licensed driving instructor or a qualified trainer who is at least 20 years old and has held a license for 4 or more consecutive years without suspension.",
    S1, 5)

add("A driver's license applicant who is 18 years of age or older must hold a learner's permit for at least how many days before taking the road test?",
    {"A": "30 days", "B": "60 days", "C": "90 days", "D": "120 days"}, "C",
    "Applicants 18 or older must obtain and hold a learner's permit for at least 90 days prior to taking the road test.",
    S1, 7)

add("A 16- or 17-year-old who completes driver education through a commercial or secondary school must wait how long after getting their learner's permit before taking the road test?",
    {"A": "60 days", "B": "90 days", "C": "120 days", "D": "180 days"}, "C",
    "Teens who complete a commercial or secondary school driving course may take the road test 120 days after the learner's permit was issued; other applicants must wait 180 days.",
    S1, 8)

add("All 16- and 17-year-old license applicants must complete at least how many hours of behind-the-wheel, on-the-road training?",
    {"A": "10 hours", "B": "20 hours", "C": "40 hours", "D": "100 hours"}, "C",
    "All 16- and 17-year-old applicants must complete at least 40 hours of behind-the-wheel training, through professional instruction, home training, or a combination.",
    S1, 9)

add("A parent or legal guardian of a 16- or 17-year-old learner's permit holder is required to complete how much instruction on teen driving laws and dangers?",
    {"A": "No instruction is required", "B": "1 hour", "C": "2 hours", "D": "8 hours"}, "C",
    "A parent or legal guardian must complete two hours of instruction covering the laws for drivers under 18 and the dangers of teen driving.",
    S1, 8)

add("During the first six months after a 16- or 17-year-old is newly licensed, who may ride as a passenger?",
    {"A": "Any friend of the new driver", "B": "Only a licensed instructor, a parent/guardian, or one person 20+ with 4+ years of unsuspended licensure", "C": "Up to two friends under age 18", "D": "No passengers are ever allowed"},
    "B",
    "During the first six months of licensure, a 16- or 17-year-old may only carry a licensed driving instructor, a parent or legal guardian, or a qualifying supervising adult -- not friends.",
    S1, 8)

add("During months seven through twelve of a 16- or 17-year-old's license, which additional passengers become allowed?",
    {"A": "Any licensed adult", "B": "Members of the driver's immediate family", "C": "Unlimited passengers of any age", "D": "One friend under age 18"},
    "B",
    "In the second six months of licensure, the only additional passengers allowed are members of the driver's immediate family.",
    S1, 8)

add("Connecticut's curfew for 16- and 17-year-old drivers generally restricts driving between which hours?",
    {"A": "9 p.m. and 6 a.m.", "B": "10 p.m. and 5 a.m.", "C": "11 p.m. and 5 a.m.", "D": "Midnight and 6 a.m."}, "C",
    "The curfew runs from 11 p.m. to 5 a.m., with exceptions for employment, school, religious activities, medical necessity, or the Safe Rides program.",
    S1, 9)

add("Besides never using a hand-held phone, what additional cell phone restriction applies specifically to learner's permit holders and 16- or 17-year-old licensed drivers?",
    {"A": "They may use hands-free calling but not texting", "B": "They may not use a cell phone or mobile electronic device at all, even hands-free", "C": "They may use a cell phone only for driving directions", "D": "There is no additional restriction beyond the adult rule"},
    "B",
    "Learner's permit holders and 16- or 17-year-old licensed drivers may not use a cell phone or mobile electronic device while driving at all, including hands-free devices.",
    S1, 8)

add("What must all 16- or 17-year-old license applicants provide proof of, in addition to their learner's permit and driver training, before taking the road test?",
    {"A": "A completed 2-hour parent training course (CS-1 form)", "B": "A college transcript", "C": "A credit report", "D": "Proof of employment"},
    "A",
    "16- and 17-year-old applicants must show proof that a parent or legal guardian completed the required two hours of parent training, documented on a CS-1 form.",
    S1, 8)

add("What is required of any first-time applicant, regardless of age, who has never held a license in Connecticut or another state?",
    {"A": "An 8-hour Safe Driving Practices course before getting a license", "B": "A criminal background check", "C": "A letter from an employer", "D": "Nothing beyond the standard knowledge and road tests"},
    "A",
    "Connecticut law requires anyone who has not previously held a license in Connecticut or elsewhere to complete an 8-hour Safe Driving Practices course before obtaining a license.",
    S1, 4)

# ============================================================
# CHAPTER 2: BEFORE YOU GET BEHIND THE WHEEL (~10 Qs)
# ============================================================
S2 = "Know Your Vehicle / Seatbelt, Cell Phone & Insurance Laws"

add("In the penny test for tire tread, what does it mean if part of Lincoln's head is covered by the tread when the penny is inserted?",
    {"A": "The tire is dangerously worn and must be replaced immediately", "B": "The tire has a safe amount of tread", "C": "The tire is over-inflated", "D": "The test is inconclusive and must be repeated"},
    "B",
    "If any part of Lincoln's head is covered by the tread, the tire has a safe amount of tread; if the tread has worn below that point, the tire's grip is greatly reduced.",
    S2, 11)

add("According to the manual, why should you never run a vehicle's engine in a closed garage?",
    {"A": "It wastes fuel", "B": "Exhaust gases can cause death inside the vehicle in a very short time", "C": "It voids the vehicle warranty", "D": "It damages the suspension system"},
    "B",
    "Gases from a leaky or running exhaust system can cause death inside a vehicle in a very short time, so the engine should never be run in a closed garage.",
    S2, 12)

add("If your vehicle has airbags, does Connecticut law still require you to wear a seatbelt?",
    {"A": "No, airbags make seatbelts unnecessary", "B": "Yes, seatbelts are required even in vehicles equipped with airbags", "C": "Only the driver must wear one; passengers are exempt if airbags are present", "D": "Only required on highways"},
    "B",
    "State law requires seatbelts to be worn even if the vehicle has airbags, because airbags do not protect against side or rear impacts or rollovers.",
    S2, 12)

add("Under Connecticut's child safety law, what is required in addition to the correct type of car seat for the child's age and weight?",
    {"A": "A five-point harness system", "B": "A mirror to monitor the child", "C": "A sunshade on the rear window", "D": "Nothing else is required"},
    "A",
    "Connecticut law requires that child restraint systems be equipped with a five-point harness.",
    S2, 13)

add("Under Connecticut's child restraint chart, which seat type is required for a child under age 2 or weighing less than 30 pounds?",
    {"A": "A booster seat", "B": "A rear-facing-only or rear-facing convertible seat with a five-point harness", "C": "A forward-facing seat with a lap belt", "D": "Any seat belt is sufficient"},
    "B",
    "Children under 2 years old, or weighing less than 30 pounds regardless of age, must use a rear-facing-only or rear-facing convertible seat with a five-point harness.",
    S2, 13)

add("A rear-facing child restraint system may not be placed in the front seat of a vehicle under what condition?",
    {"A": "If the front passenger seat has a functional side airbag", "B": "If the vehicle has fewer than four doors", "C": "If the vehicle is more than 10 years old", "D": "There is no such restriction"},
    "A",
    "The law prohibits placing a rear-facing child restraint system in the front seat of a vehicle that has a functional passenger-side airbag.",
    S2, 13)

add("Connecticut law requires which passengers, beyond those needing a child restraint system, to wear a seat safety belt?",
    {"A": "Only the front-seat passenger", "B": "Any passenger between 7 and 16 years old", "C": "Only passengers over 18", "D": "No specific age group; it's the passenger's own choice"},
    "B",
    "All drivers are obligated to ensure that any passenger between 7 and 16 years old is wearing a seat safety belt.",
    S2, 13)

add("What is the fine for a driver or passenger who is cited for not wearing a seatbelt in Connecticut?",
    {"A": "$25", "B": "$50", "C": "$75", "D": "$150"}, "C",
    "A driver or passenger who fails to wear a seatbelt can be cited for a seatbelt violation and fined $75.",
    S2, 12)

add("Which age group of drivers is prohibited from using a cell phone or mobile electronic device while driving, even in hands-free mode?",
    {"A": "All drivers, with no exceptions", "B": "Drivers who are 16 or 17 years old", "C": "Drivers over age 65", "D": "Only commercial drivers"},
    "B",
    "Drivers who are 16 or 17 years old may not use any type of cell phone or mobile electronic device while driving, including hands-free devices.",
    S2, 13)

add("An adult driver (18 or older) in Connecticut who is not a peace officer, firefighter, or ambulance driver on duty may legally use a cell phone while driving only if it is which type of device?",
    {"A": "A hand-held phone held in one hand", "B": "A hands-free mobile telephone accessory", "C": "Any device, as long as it's used briefly", "D": "Cell phone use is never legal while driving"},
    "B",
    "Adult drivers are permitted only to use hands-free mobile telephone accessories; hand-held phone use while operating a vehicle on a public highway is prohibited.",
    S2, 13)

add("According to Connecticut cell phone law, when is it legal to use a hand-held phone while your vehicle is stopped in traffic?",
    {"A": "It is legal any time the vehicle is not moving", "B": "It is not legal; the ban applies even when temporarily stopped due to traffic or a signal", "C": "Only if the call lasts less than one minute", "D": "Only on highways"},
    "B",
    "State law prohibits using a hand-held phone even when a vehicle is only temporarily stopped because of traffic, road conditions, or a traffic control signal.",
    S2, 13)

add("What happens if a registered vehicle owner fails to maintain continuous insurance coverage and does not respond to a DMV warning notice?",
    {"A": "Nothing, as long as insurance is eventually obtained", "B": "The vehicle's registration will be suspended", "C": "The owner's driver's license is automatically revoked for life", "D": "A one-time $10 fee is charged"},
    "B",
    "Failure to respond to a DMV warning notice about a lapse in insurance coverage results in suspension of the vehicle's registration.",
    S2, 13)

# ============================================================
# CHAPTER 3: DRIVING BEHAVIORS -- largest chapter (~62 Qs)
# ============================================================
S3a = "Good Driving Practices"

add("Safer drivers tend to look how far ahead of their vehicle while driving?",
    {"A": "3 seconds", "B": "6 seconds", "C": "12 seconds", "D": "20 seconds"}, "C",
    "Safer drivers look at least 12 seconds ahead of their vehicle, which is about one city block in town or about a quarter mile on the highway.",
    S3a, 14)

add("On the highway, looking 12 seconds ahead is roughly equal to how much distance?",
    {"A": "One car length", "B": "About four city blocks, or a quarter mile", "C": "One mile", "D": "Ten miles"}, "B",
    "On the highway, 12 seconds of travel is about four city blocks, or roughly a quarter of a mile.",
    S3a, 14)

add("For best control of the steering wheel, the manual recommends placing your left hand and right hand at approximately which clock positions?",
    {"A": "Left hand 8 to 10 o'clock, right hand 2 to 4 o'clock", "B": "Left hand 12 o'clock, right hand 6 o'clock", "C": "Both hands at 12 o'clock", "D": "Left hand 3 o'clock, right hand 9 o'clock"},
    "A",
    "The manual recommends placing your left hand between the 8 and 10 o'clock positions and your right hand between the 2 and 4 o'clock positions.",
    S3a, 14)

add("Before starting a vehicle with an automatic transmission, what must the shift selector be in?",
    {"A": "Drive", "B": "Neutral", "C": "Park", "D": "Reverse"}, "C",
    "For a vehicle with an automatic transmission, you must put the shift selector in park before starting the engine.",
    S3a, 14)

S3b = "Work Zones"

add("What color background do all temporary work-zone signs use?",
    {"A": "Yellow", "B": "Orange", "C": "Blue", "D": "Green"}, "B",
    "All temporary signs in work zones have an orange background with black letters or symbols.",
    S3b, 15)

add("In Connecticut, a driver convicted of speeding, disobeying traffic control devices, or endangering a worker within a highway work zone may face a fine of up to how much?",
    {"A": "$100", "B": "$500", "C": "$1,000", "D": "$2,500"}, "C",
    "Convictions for violations such as speeding or endangering a highway worker within a work zone can bring fines of up to $1,000, along with license points and possible driver retraining.",
    S3b, 15)

add("Distracted-driving fines for illegally using a hand-held cellphone are doubled under what circumstance?",
    {"A": "On any state highway", "B": "While driving in a work zone", "C": "On weekends only", "D": "There is no such doubling"},
    "B",
    "Distracted driving fines are doubled for anyone convicted of illegally using a hand-held cellphone or mobile electronic device while driving in a work zone.",
    S3b, 15)

add("If there are no reduced speed limit signs posted within a work zone, what speed limit should you follow?",
    {"A": "10 mph below the normal posted limit", "B": "The normal posted speed limit for that road", "C": "25 mph regardless of the normal limit", "D": "Whatever speed feels safe, with no limit"},
    "B",
    "If a work zone has no signs indicating a reduced speed limit, you should obey the normal posted speed limit for that road.",
    S3b, 15)

S3c = "Sharing the Road -- Vulnerable Users, Emergency Vehicles, Pedestrians"

add("Under Connecticut's Vulnerable User's Law, how much distance must a driver allow when passing a vulnerable road user such as a pedestrian or highway worker?",
    {"A": "1 foot", "B": "2 feet", "C": "3 feet", "D": "6 feet"}, "C",
    "Connecticut's Vulnerable User's Law requires drivers to allow three feet of distance when passing a vulnerable user.",
    S3c, 16)

add("Under the 'Move Over Law,' what must a driver do when passing any vehicle pulled over on the roadway?",
    {"A": "Sound the horn to alert the stopped vehicle", "B": "Slow down below the posted speed limit and move over a lane when it is safe to do so", "C": "Stop completely until the vehicle moves", "D": "Flash the high beams twice"},
    "B",
    "The Move Over Law requires drivers to slow down below the posted speed limit and move over one lane whenever it is safe to do so when passing a vehicle stopped on the roadway.",
    S3c, 16)

add("How must you respond when you see or hear an emergency vehicle with sirens or flashing lights approaching from any direction?",
    {"A": "Speed up to clear the intersection first", "B": "Pull over to the right edge of the road and stop until it has passed", "C": "Continue at the same speed and same lane position", "D": "Pull to the left side of the road"},
    "B",
    "You must pull over to the right edge of the road, or as near to the right as possible, and remain stopped until the emergency vehicle has passed, unless directed otherwise by an officer or firefighter.",
    S3c, 16)

add("Where does a marked or unmarked crosswalk exist at an intersection, according to the manual?",
    {"A": "Only where painted lines are visible", "B": "At every intersection, even without painted lines", "C": "Only at intersections with traffic lights", "D": "Only on roads with posted speed limits under 30 mph"},
    "B",
    "There is a crosswalk at every intersection, even if it is not marked by painted lines; drivers must still yield to pedestrians there.",
    S3c, 16)

add("A pedestrian who steps to the curb and raises a hand toward oncoming traffic at a crosswalk is doing what, under Connecticut law?",
    {"A": "Signaling a friend, which drivers can ignore", "B": "Indicating intent to cross, which requires drivers to yield", "C": "Nothing legally significant", "D": "Requesting a ride"},
    "B",
    "Raising a hand and arm toward oncoming traffic while stepping to the curb indicates a pedestrian's intent to cross, and drivers must yield the right-of-way.",
    S3c, 17)

add("What must a driver do when a pedestrian using a guide dog or carrying a white cane is crossing the street?",
    {"A": "Proceed if the driver has a green light", "B": "Always yield the right-of-way and remain stopped until the pedestrian is out of the road, even with a green light", "C": "Sound the horn to alert the pedestrian", "D": "Yield only if the crosswalk is marked"},
    "B",
    "Pedestrians with a guide dog or white cane have absolute right-of-way; drivers must stop and stay stopped until they are completely out of the road, even if the light is green.",
    S3c, 17)

add("Why does the manual say you should not sound your horn near a pedestrian who has a guide dog or white cane?",
    {"A": "It is against the law to use a horn at any time near pedestrians", "B": "It could confuse or frighten the pedestrian", "C": "It could damage the horn", "D": "There is no rule against it"},
    "B",
    "The manual specifically warns against using your horn near a pedestrian with a guide dog or white cane, because it could confuse or frighten them.",
    S3c, 36)

S3d = "Sharing the Road -- Bicyclists"

add("How are bicyclists classified under Connecticut traffic law when riding on a roadway?",
    {"A": "As pedestrians", "B": "As vehicles, subject to the same rules of the road as motor vehicles", "C": "They have no legal status", "D": "As a special category exempt from all traffic laws"},
    "B",
    "Bicyclists are considered vehicles when used on roadways and are expected to follow the same rules of the road as motorized vehicles.",
    S3d, 17)

add("What minimum passing distance must a driver give a bicyclist when passing?",
    {"A": "1 foot", "B": "2 feet", "C": "3 feet", "D": "5 feet"}, "C",
    "Drivers must slow down and pass only when they can give a minimum of three feet of distance between the vehicle and the bicycle.",
    S3d, 17)

add("What happens to the fine for a driver who fails to yield the right-of-way to a bicyclist in Connecticut?",
    {"A": "It is cut in half", "B": "It stays the same as any other right-of-way violation", "C": "It is doubled", "D": "There is no fine, only a warning"},
    "C",
    "Fines are doubled for a driver's failure to yield the right-of-way to a bicyclist.",
    S3d, 17)

add("At what minimum age does Connecticut law require a bicyclist to wear a helmet?",
    {"A": "There is no age requirement", "B": "Under age 16", "C": "Under age 12", "D": "Under age 21"}, "B",
    "Bicyclists under 16 years of age are required to wear a helmet; those 16 or older are encouraged to wear one as a safety precaution but are not required to.",
    S3d, 17)

add("A driver about to make a right turn should not pass a bicyclist immediately before the turn. What should the driver do instead?",
    {"A": "Speed past the bicyclist and turn quickly", "B": "Slow down and let the bicyclist clear the intersection before turning", "C": "Sound the horn and turn immediately", "D": "Stop completely and wait for the bicyclist to dismount"},
    "B",
    "To avoid a collision, a driver should slow down and let the cyclist clear the intersection before completing the right turn, rather than passing immediately before turning.",
    S3d, 17)

add("When may a driver legally stop, park, or drive in a designated bicycle lane or path?",
    {"A": "Never, under any circumstances", "B": "When entering or leaving a driveway or alley, when directed by police, or during an emergency", "C": "Any time there is no bicyclist visible", "D": "Only between 9 a.m. and 5 p.m."}, "B",
    "Drivers may not stop, park, or drive in a bicycle lane or path except when entering or leaving a driveway or alley, performing official duties, being directed by a police officer, or responding to an emergency.",
    S3d, 17)

add("What are bicyclists required to use to signal a turn or stop, according to the manual?",
    {"A": "A horn", "B": "Hand signals", "C": "Brake lights, which are mandatory on all bicycles", "D": "No signal is required of bicyclists"},
    "B",
    "Bicyclists are required to use hand signals, as shown in the manual, when turning and stopping.",
    S3d, 17)

S3e = "Sharing the Road -- Motorcycles"

add("Approximately what share of motorcycle crashes involve another motor vehicle turning left in front of the motorcyclist?",
    {"A": "About 5 percent", "B": "About 40 percent", "C": "About 75 percent", "D": "About 95 percent"}, "B",
    "About one-half of all motorcycle crashes involve another vehicle, and nearly 40 percent of those were caused by the other vehicle turning left in front of the motorcyclist.",
    S3e, 18)

add("Why should you not assume a motorcycle is about to turn just because its turn signal is flashing?",
    {"A": "Motorcycle turn signals are always broken", "B": "Motorcycle signals may not self-cancel, and the rider may have forgotten to turn it off", "C": "Motorcycles do not have turn signals", "D": "Turn signals on motorcycles only indicate braking"},
    "B",
    "Motorcycle turn signals may not self-cancel, so the rider may have simply forgotten to turn it off; wait until the motorcycle actually begins to turn before pulling out.",
    S3e, 18)

add("What following distance does the manual recommend when driving behind a motorcyclist?",
    {"A": "1 second", "B": "3 to 4 seconds, or more in wet conditions", "C": "10 seconds minimum", "D": "There is no recommended distance"},
    "B",
    "When following a motorcyclist, allow a 3-to-4-second following distance, or more in wet conditions, since motorcycles can stop quickly.",
    S3e, 18)

add("When a motorcycle is passing your vehicle, what should you do?",
    {"A": "Speed up to make the pass quicker", "B": "Maintain your lane position and speed, and never interfere with the pass", "C": "Move toward the center of your lane", "D": "Flash your high beams at the rider"},
    "B",
    "When a motorcycle is passing, maintain your lane position and speed and allow the motorcyclist to complete the maneuver without interference.",
    S3e, 18)

S3f = "Sharing the Road -- Slow Vehicles, Ice Cream Trucks, Horses"

add("What decal typically appears on the back of slow-moving vehicles such as farm tractors traveling 25 mph or less?",
    {"A": "A yellow diamond", "B": "An orange triangle", "C": "A red octagon", "D": "A blue square"}, "B",
    "Slow-moving vehicles such as farm tractors, animal-drawn vehicles, and roadway maintenance vehicles typically display an orange triangle slow-moving vehicle decal.",
    S3f, 18)

add("Using the four-second sight-distance rule, what does it mean if you reach a fixed object before finishing the count 'four-one-thousand'?",
    {"A": "You are driving at a safe speed", "B": "You are driving too fast for your sight distance and should slow down", "C": "The rule only applies at night", "D": "You should speed up to clear the area faster"},
    "B",
    "If you reach the object before finishing the four-second count, you are driving too fast for the distance you can see and must slow down.",
    S3f, 18)

add("When approaching or overtaking an ice cream truck that has its flashing lights and stop signal arm extended, how close may you get before stopping?",
    {"A": "You must stop at least 10 feet from the front or back of the truck", "B": "You must stop at least 50 feet away", "C": "There is no stopping requirement", "D": "You must stop only if children are visible"},
    "A",
    "State law requires drivers to stop at least 10 feet from the front or back of an ice cream truck that is displaying flashing lights with its stop and crossing arms extended.",
    S3f, 18)

add("After stopping for an ice cream truck, at what maximum speed may you proceed past it?",
    {"A": "5 mph", "B": "15 mph", "C": "25 mph", "D": "There is no speed restriction once stopped"},
    "A",
    "After stopping, you may proceed past the ice cream truck at a reasonable speed, up to 5 mph, while yielding to any pedestrian crossing to or from it.",
    S3f, 18)

add("What must a driver do when approaching a horse being ridden or led along a public road?",
    {"A": "Sound the horn to alert the horse", "B": "Reduce speed, or stop if necessary, to avoid startling or endangering the horse", "C": "Pass as quickly as possible", "D": "There is no special requirement"},
    "B",
    "Drivers must reduce speed, or stop if necessary, when approaching a horse, and it is illegal to sound the horn or make loud noises near one.",
    S3f, 18)

S3g = "Sharing the Road -- Trucks, Tractor-Trailers and RVs"

add("What is a 'No-Zone' around a large truck, bus, or RV?",
    {"A": "An area where parking is always prohibited", "B": "A danger area, including blind spots, where the vehicle's driver may not be able to see you", "C": "A designated passing lane for smaller vehicles", "D": "A zone where speed limits do not apply"},
    "B",
    "No-Zones are danger areas around trucks, buses, and RVs -- including blind spots -- where the driver of that vehicle may not be able to see your car.",
    S3g, 19)

add("A truck's rear No-Zone blind spot can extend approximately how far behind the vehicle?",
    {"A": "About 20 feet", "B": "About 50 feet", "C": "About 100 feet", "D": "About 200 feet"}, "D",
    "A truck's blind spots may stretch up to about 20 feet in front of the cab and approximately 200 feet behind the truck.",
    S3g, 19)

add("If you cannot see a truck driver's face in the truck's side mirror, what does that tell you?",
    {"A": "Nothing; mirrors don't affect visibility both ways", "B": "The truck driver cannot see you either", "C": "The truck's mirror is broken", "D": "You are following at a safe distance"},
    "B",
    "If you can't see the driver's face in the truck's side mirror, the driver can't see you -- meaning you are in that vehicle's No-Zone.",
    S3g, 19)

add("What is the recommended minimum following distance when driving behind a truck?",
    {"A": "1 second", "B": "2 seconds", "C": "3 seconds", "D": "There is no recommendation"},
    "C",
    "Never follow a truck at a time interval of less than three seconds, since following too closely leaves you unable to see around the truck or be seen by its driver.",
    S3g, 20)

add("If a truck is preparing to back into a loading area, what should you do?",
    {"A": "Quickly drive around it to save time", "B": "Stop and give the truck a chance to back up safely", "C": "Honk continuously until it stops", "D": "Pull directly behind it and wait bumper to bumper"},
    "B",
    "If you see a truck driver attempting to back up, stop and give them a chance to do so safely; never attempt to drive around a backing truck.",
    S3g, 20)

add("On a road where your direction of travel has fewer than three lanes, Connecticut law generally requires you to drive in which lane except when passing?",
    {"A": "The left lane", "B": "The center lane", "C": "The right lane", "D": "Whichever lane has less traffic"},
    "C",
    "When your direction of travel is less than three lanes, Connecticut law requires you to drive in the right lane, except when passing or preparing for a left turn or left-side exit.",
    S3g, 20)

S3h = "Maintaining a Space Cushion"

add("When merging onto a roadway, about how many seconds of opening in traffic should you look for?",
    {"A": "1 second", "B": "2 seconds", "C": "4 seconds", "D": "8 seconds"}, "C",
    "Any time you want to merge with traffic, you need an opening of about four seconds to safely enter with a proper cushion of space.",
    S3h, 20)

add("What is the 'three-second rule' used to check?",
    {"A": "The time it takes to change lanes", "B": "Whether you are following the vehicle ahead too closely", "C": "The time needed to complete a U-turn", "D": "How long a yellow light stays on"},
    "B",
    "The three-second rule is a way to check your following distance: if you reach a fixed point before finishing a three-second count after the vehicle ahead passed it, you are following too closely.",
    S3h, 21)

add("According to the manual, which of these situations calls for increasing your following distance to about four seconds?",
    {"A": "Driving on a sunny, dry day with light traffic", "B": "Following a motorcycle, or driving on slippery roads", "C": "Driving well below the speed limit", "D": "Driving with your high beams on"},
    "B",
    "The four-second following distance is recommended in situations such as slippery roads, following a motorcycle, being tailgated, or following a vehicle whose driver can't see you.",
    S3h, 21)

add("If you are being tailgated and there is no lane available to move into, what does the manual recommend?",
    {"A": "Slam on the brakes to warn the tailgater", "B": "Speed up until the tailgater backs off", "C": "Wait until the road ahead is clear, then reduce speed gradually", "D": "Swerve side to side"},
    "C",
    "If you cannot move to another lane, wait until the road ahead is clear and then reduce your speed gradually to encourage the tailgater to pass; never brake suddenly to discourage them.",
    S3h, 22)

add("When must you allow at least three feet of space between your vehicle and a bicycle?",
    {"A": "Only on highways", "B": "Whenever passing a bicycle", "C": "Only in a marked bike lane", "D": "There is no specific distance required"},
    "B",
    "You must allow at least three feet of space between your vehicle and a bicycle any time you pass one.",
    S3h, 22)

S3i = "Changing Lanes, Passing, Turning, Backing"

add("When changing several lanes at once, what does the manual recommend?",
    {"A": "Cross all lanes at the same time as quickly as possible", "B": "Take the lanes one at a time, checking blind spots for each", "C": "Only change lanes when stopped at a red light", "D": "Signal once and cross without further checks"},
    "B",
    "If you need to cross several lanes, take them one lane at a time, checking your blind spots for each lane before moving into it.",
    S3i, 23)

add("At 55 mph, roughly how much distance do you need to safely complete a pass, according to the manual's 10-second rule?",
    {"A": "About 400 feet", "B": "About 800 feet", "C": "Over 1,600 feet, or about a third of a mile", "D": "About 3 miles"}, "C",
    "At 55 mph you need about a 10-second gap to pass, and because an oncoming vehicle covers the same distance in that time, you need over 1,600 feet -- roughly a third of a mile -- of clear space.",
    S3i, 23)

add("Before you return to your original lane after passing another vehicle, what should you check for?",
    {"A": "That your turn signal is off", "B": "That you can see both headlights of the passed vehicle in your rearview mirror", "C": "That the passed driver has waved you back in", "D": "Nothing further is necessary once you are ahead"},
    "B",
    "It is safe to return to the driving lane when you can see both headlights of the vehicle you just passed in your rearview mirror.",
    S3i, 23)

add("Where does the manual say it is especially dangerous to pass because a vehicle is likely to enter or cross the road?",
    {"A": "On long, straight rural highways", "B": "At intersections, railroad crossings, and shopping center entrances", "C": "In the far-left lane of a multi-lane freeway", "D": "On bridges only"},
    "B",
    "Passing is dangerous at places like intersections, railroad crossings, and shopping center entrances, where a vehicle is likely to enter or cross the road.",
    S3i, 23)

add("When making a right turn, what mistake should a driver avoid?",
    {"A": "Signaling before the turn", "B": "Swinging wide to the left before making the turn", "C": "Checking mirrors before turning", "D": "Slowing down before the turn"},
    "B",
    "On right turns, avoid swinging wide to the left first, since a driver behind you may think you are changing lanes or turning left and attempt to pass on the right.",
    S3i, 24)

add("What is illegal about backing a vehicle in a travel lane, except in specific situations?",
    {"A": "Backing in a travel lane is always legal", "B": "It is illegal and unsafe, except when parallel parking or performing a three-point/K-turn", "C": "It is only illegal at night", "D": "It is illegal only on divided highways"},
    "B",
    "Backing a vehicle in any travel lane is illegal and unsafe, except when parallel parking or performing a three-point or K-turn.",
    S3i, 24)

add("When backing your vehicle, the manual says you should primarily rely on which technique?",
    {"A": "The rearview mirror only", "B": "The side mirrors only", "C": "Turning around and looking directly through the rear window over your right shoulder", "D": "A backup camera exclusively"},
    "C",
    "Turn around and look directly through the rear window over your right shoulder when backing; you cannot see directly behind the vehicle using mirrors alone.",
    S3i, 24)

add("If you miss your exit or turn on a road, what does the manual say you should do?",
    {"A": "Back up carefully to the exit", "B": "Continue on to a place where you can safely turn around", "C": "Stop in the travel lane and wait for a gap", "D": "Make an immediate U-turn regardless of signs"},
    "B",
    "If you miss your turn or exit, do not back up; instead, continue on to where you can safely turn around.",
    S3i, 24)

S3j = "Visibility"

add("How far ahead should you be able to see on a hill or curve, according to the manual's guidance on visibility?",
    {"A": "About 100 feet", "B": "About one city block", "C": "At least one-third of a mile, about 10 seconds ahead", "D": "There is no specific distance given"},
    "C",
    "You should be able to see at least one-third of a mile, or about 10 seconds, ahead on a hill or curve; if you can't, treat it as if an oncoming vehicle is just out of sight.",
    S3j, 24)

add("Why should you not begin passing another vehicle if you are within one-third of a mile of a hill or curve?",
    {"A": "It is only a courtesy, not a safety issue", "B": "You should assume an oncoming vehicle may be just out of sight", "C": "Passing near hills is only illegal at night", "D": "There is no restriction near hills or curves"},
    "B",
    "Any time your view is blocked by a hill or curve, you should assume an oncoming vehicle is just out of sight and avoid starting a pass within one-third of a mile of it.",
    S3j, 24)

add("The manual lists 'rubbernecking' -- slowing to stare at a crash or roadside activity -- as risky because it can lead to what?",
    {"A": "A ticket for distracted driving only", "B": "Running into a vehicle ahead that has slowed or stopped", "C": "Vehicle damage from road debris", "D": "It has no real safety consequence"},
    "B",
    "Slowing down to stare at roadside activity, known as rubbernecking, can cause you to run into a vehicle ahead that has slowed or stopped, and it also increases congestion.",
    S3j, 24)

S3k = "Hazardous Conditions"

add("On a wet road, about how much should you reduce your speed compared to dry-road conditions?",
    {"A": "No reduction is needed", "B": "About 10 mph", "C": "Half your normal speed", "D": "About 40 mph"}, "B",
    "On a wet road you should reduce your speed by about 10 mph, since the vehicle's tires do not grip as well as on a dry road.",
    S3k, 25)

add("On packed snow, how much should you reduce your driving speed?",
    {"A": "No reduction is necessary", "B": "By about 10 mph", "C": "Cut your speed in half", "D": "Drive at the posted limit but brake earlier"},
    "C",
    "On packed snow, you should cut your speed in half; on ice, you must slow to a crawl.",
    S3k, 25)

add("Studded tires are permitted in Connecticut during which period?",
    {"A": "Year-round", "B": "November 15 through April 30", "C": "December 1 through February 28", "D": "Studded tires are never permitted"},
    "B",
    "Studded tires are permitted in Connecticut from November 15th through April 30th.",
    S3k, 25)

add("Why can pavement be especially slippery during the first few minutes of rain on a hot day?",
    {"A": "The road surface temporarily becomes colder", "B": "Heat brings oil in the asphalt to the surface, and it hasn't washed off yet", "C": "Hot pavement repels water, causing extra splashing", "D": "There is no increased slipperiness in this situation"},
    "B",
    "Heat causes oil in the asphalt to rise to the surface, and the road stays more slippery than usual until that oil is washed away by the rain.",
    S3k, 25)

add("At approximately what speed do most tires begin to lose good traction on a wet roadway, risking hydroplaning?",
    {"A": "15 mph", "B": "35 mph", "C": "55 mph", "D": "75 mph"}, "B",
    "On a wet road, most tires have good traction up to about 35 mph; beyond that, tires can begin to ride up on the water, a condition called hydroplaning.",
    S3k, 25)

add("If your vehicle begins to hydroplane and lose traction, what should you do with the steering wheel?",
    {"A": "Turn it sharply to regain control immediately", "B": "Keep it straight and only turn slowly if absolutely necessary", "C": "Turn it rapidly back and forth", "D": "Let go of the wheel entirely"},
    "B",
    "If you feel your tires lose traction, ease off the gas and keep the steering wheel straight; only turn slowly if it's an emergency, since a sharp turn can cause a skid.",
    S3k, 25)

add("Bridges and overpasses tend to ice over before other roadways because of what reason?",
    {"A": "They receive more direct sunlight", "B": "They lack the earth underneath that insulates other pavement from the cold", "C": "They are always shaded", "D": "Bridge pavement is a different material that attracts moisture"},
    "B",
    "Bridges and overpasses do not have earth underneath them to insulate against the cold, so they can become icy even when other pavement is not.",
    S3k, 25)

S3l = "Dangerous Driving Behaviors -- Aggressive Driving, Distraction, Fatigue"

add("What does the manual recommend if another driver's aggressive behavior makes you want to retaliate?",
    {"A": "Retaliate to teach them a lesson", "B": "Leave punishment to the police and report the incident when it is safe to do so", "C": "Flash your headlights repeatedly", "D": "Follow them until they stop"},
    "B",
    "Rather than retaliating, the manual advises leaving punishment to the police and reporting instances of aggressive driving once you reach your destination.",
    S3l, 26)

add("According to the manual, what should you do with your following distance when you notice a driver who appears to be distracted?",
    {"A": "Follow more closely so you can react faster", "B": "Maintain a safe following distance of about 3 to 4 seconds and give them extra room", "C": "Pass immediately regardless of conditions", "D": "Flash your lights to get their attention"},
    "B",
    "Give a distracted driver plenty of room and maintain a safe following distance of 3 to 4 seconds, since they may not be aware of your presence.",
    S3l, 27)

add("Which age group does the manual identify as regularly sleep-deprived and at special risk of a fatigue-related crash?",
    {"A": "Ages 16 to 24", "B": "Ages 25 to 35", "C": "Ages 40 to 50", "D": "Ages 60 and older"}, "A",
    "Young adults ages 16 to 24 often need more sleep than the average adult and are identified as being at special risk for fatigue-related crashes.",
    S3l, 28)

add("What does the manual suggest as a proper way to deal with drowsiness while driving?",
    {"A": "Turn up the radio and push through", "B": "Pull off the road, park in a safe place, and take a 15-to-20-minute nap", "C": "Drink several cups of coffee and continue immediately", "D": "Roll down the windows and keep driving at the same speed"},
    "B",
    "If you show signs of drowsiness, pull off the road, park in a safe place, and take a short nap of about 15 to 20 minutes.",
    S3l, 28)

add("According to the manual, drivers should take a break roughly how often on a long trip?",
    {"A": "Every 500 miles or 8 hours", "B": "Every 100 miles or about 2 hours", "C": "Only at the halfway point", "D": "Breaks are not recommended, as they interrupt focus"},
    "B",
    "The manual recommends scheduling proper breaks about every 100 miles or every 2 hours during long trips.",
    S3l, 28)

S3m = "Drinking and Driving"

add("According to the manual, what is the only effective way to lower your blood alcohol content (BAC) once you've been drinking?",
    {"A": "Drinking coffee", "B": "Taking a cold shower", "C": "Letting time pass", "D": "Exercising vigorously"}, "C",
    "There is no way to sober up quickly -- coffee, fresh air, exercise, and cold showers do not help. Time is the only thing that will lower your BAC.",
    S3m, 33)

add("In Connecticut, a driver under age 21 could be considered legally impaired after how much alcohol?",
    {"A": "Only after three or more drinks", "B": "Only if visibly intoxicated", "C": "After just one drink", "D": "Age does not affect the impairment threshold"},
    "C",
    "In Connecticut, people under 21 years old could be considered impaired after having only one drink of alcohol.",
    S3m, 33)

add("Why does the manual warn against combining alcohol with other drugs, prescription or over-the-counter?",
    {"A": "It has no additional effect beyond alcohol alone", "B": "The combination can multiply alcohol's effects or add effects of its own", "C": "It is only dangerous when combined with illegal drugs", "D": "It only affects reaction time, not judgment"},
    "B",
    "Combining alcohol with other drugs can multiply alcohol's effects or add separate effects of its own, further reducing your ability to drive safely.",
    S3m, 33)

S3n = "Alcohol and the Law"

add("If a driver fails a BAC test after a DUI arrest, for how long, at minimum, will the operator's license be suspended?",
    {"A": "10 days", "B": "45 days", "C": "6 months", "D": "1 year"}, "B",
    "If a driver fails a BAC test, the operator's license will be suspended for at least 45 days, and an ignition interlock device will be required as a condition of reinstatement.",
    S3n, 33)

add("Connecticut's zero-tolerance law defines impairment for drivers under 21 as a blood alcohol content of what level or higher?",
    {"A": "0.00%", "B": "0.02%", "C": "0.05%", "D": "0.08%"}, "B",
    "Connecticut's zero-tolerance law sets the threshold for drivers under 21 at a BAC of two hundredths of one percent (.02%) or higher, on both public roads and private property.",
    S3n, 33)

add("If a driver refuses to take a BAC test after being arrested for DUI, what happens to their operator's license, regardless of age?",
    {"A": "Nothing, since no test was completed", "B": "It is suspended for at least 45 days", "C": "It is suspended for exactly 10 days", "D": "Only a warning is issued"},
    "B",
    "Regardless of age, refusing to take a BAC test results in a license suspension of at least 45 days and a required ignition interlock device.",
    S3n, 33)

S3o = "Stopping for Police and Operator Retraining"

add("What visual signal do police vehicles typically use when attempting to stop a driver?",
    {"A": "Flashing amber lights only", "B": "Flashing blue, or flashing blue and red, lights", "C": "A solid white spotlight only", "D": "Flashing green lights"}, "B",
    "Police vehicles attempting to stop drivers typically use a flashing blue, or flashing blue and red, light or an audible signal.",
    S3o, 35)

add("When you are pulled over at night, what does the manual recommend doing before the officer approaches?",
    {"A": "Turn off all vehicle lights", "B": "Turn on the vehicle's interior light", "C": "Get out of the vehicle immediately", "D": "Flash your high beams repeatedly"},
    "B",
    "If stopped at night, turn on the vehicle's interior light after stopping and before the officer approaches.",
    S3o, 35)

add("Who is generally required to complete Connecticut's Operator Retraining Program after two or more moving violations?",
    {"A": "Only drivers 65 and older", "B": "Anyone age 24 or younger", "C": "Only commercial drivers", "D": "No one; the program is optional"},
    "B",
    "Anyone age 24 or younger who commits two or more moving violations or suspension violations must complete the DMV-certified Operator Retraining Program.",
    S3o, 35)

# ============================================================
# CHAPTER 4: ROAD SAFETY -- RULES OF THE ROAD (~19 Qs)
# ============================================================
S4a = "Speed Limits and Stopping"

add("Posted speed limits are set for what kind of driving conditions?",
    {"A": "The worst possible conditions", "B": "Ideal conditions", "C": "Nighttime conditions only", "D": "Conditions with heavy traffic"},
    "B",
    "Speed limits are posted for ideal conditions; you must slow down below the posted limit when the road is wet or icy, visibility is poor, or traffic is heavy.",
    S4a, 36)

add("Roughly how much farther does it take a vehicle to stop at 60 mph compared to 30 mph?",
    {"A": "About the same distance", "B": "Twice the distance", "C": "Over three times the distance", "D": "Ten times the distance"}, "C",
    "Stopping at 60 mph takes over three times the distance it takes at 30 mph, not merely twice as one might assume.",
    S4a, 36)

add("At about 50 mph on dry pavement with good tires and brakes, roughly how far does it take to react and bring a vehicle to a stop?",
    {"A": "About 50 feet", "B": "About 200 feet", "C": "About 400 feet", "D": "About 1,000 feet"}, "C",
    "At 50 mph, it can take about 400 feet -- roughly the length of a city block -- to react to a hazard and bring the vehicle to a stop.",
    S4a, 36)

S4b = "Right-of-Way"

add("At an intersection with no stop sign, yield sign, or traffic signal, which vehicle generally has the right-of-way?",
    {"A": "The vehicle that arrives first, regardless of position", "B": "The vehicle coming from the right", "C": "The larger vehicle", "D": "The vehicle already signaling a turn"},
    "B",
    "At an intersection with no stop sign, yield sign, or signal, drivers must yield to vehicles coming from the right.",
    S4b, 36)

add("At a four-way stop, if two vehicles arrive at exactly the same time, which one has the right-of-way?",
    {"A": "The vehicle on the left", "B": "The vehicle on the right", "C": "Whichever vehicle is larger", "D": "Neither; both must wait for a third vehicle to arrive"},
    "B",
    "At a four-way stop, the driver who arrives first goes first; if two vehicles arrive at the same time, the vehicle on the right goes first.",
    S4b, 37)

add("A driver turning left at an intersection must yield to which traffic?",
    {"A": "Oncoming vehicles going straight", "B": "No one; left-turning traffic always has priority", "C": "Only pedestrians, not vehicles", "D": "Only vehicles turning right"},
    "A",
    "Drivers turning left must yield to oncoming vehicles that are going straight through the intersection.",
    S4b, 36)

add("Under what circumstance are you not required to stop for a school bus displaying flashing red lights?",
    {"A": "If you are running late", "B": "If the bus is traveling toward you and a median or physical barrier separates the roadways", "C": "If there are no children visible near the bus", "D": "If your vehicle has its own flashing hazard lights on"},
    "B",
    "You are not required to stop for a school bus with flashing red lights only if it is traveling toward you and a median or other physical barrier separates the roadway.",
    S4b, 37)

add("After a stopped school bus's red lights stop flashing, what should a driver do before proceeding?",
    {"A": "Proceed immediately, since the danger has passed", "B": "Watch for children until they have completely left the roadway and it is safe to proceed", "C": "Honk before proceeding", "D": "Wait exactly 30 seconds before proceeding"},
    "B",
    "After the school bus's red lights stop flashing, you should watch for children along the road and not proceed until they have completely left the roadway.",
    S4b, 37)

add("Whose signals take priority at an intersection if a police officer's directions contradict the traffic signal?",
    {"A": "The traffic signal always takes priority", "B": "The police officer's signals take priority", "C": "Drivers may choose whichever they prefer", "D": "Neither; drivers should stop and wait for the conflict to resolve"},
    "B",
    "Drivers must obey signals given by a law enforcement officer, even if the officer's directions contradict the traffic signal.",
    S4b, 36)

S4c = "Roundabouts and U-Turns"

add("When approaching a roundabout, entering traffic must yield to which traffic?",
    {"A": "No one; entering traffic always has the right-of-way", "B": "Traffic already circulating in the roundabout", "C": "Only vehicles that are turning right", "D": "Only pedestrians, not vehicles"},
    "B",
    "Entering traffic must yield the right-of-way to traffic already circulating within the roundabout, as well as to pedestrians in the crosswalk.",
    S4c, 37)

add("What should you never do while driving through a roundabout?",
    {"A": "Use your turn signal", "B": "Stop within the roundabout to let other traffic enter from another leg", "C": "Yield to pedestrians in the crosswalk", "D": "Slow down before entering"},
    "B",
    "You should never stop within a roundabout to allow traffic to enter from another leg; keep moving once you have entered.",
    S4c, 37)

add("Where are U-turns never legal in Connecticut, according to the manual?",
    {"A": "On residential streets", "B": "On an expressway", "C": "At any intersection", "D": "U-turns are always legal"},
    "B",
    "U-turns are never legal on an expressway; elsewhere, you must check for signs prohibiting them before making one.",
    S4c, 37)

S4d = "Parking"

add("How close to a fire hydrant is a driver prohibited from parking?",
    {"A": "Within 5 feet", "B": "Within 10 feet", "C": "Within 20 feet", "D": "Within 25 feet"}, "B",
    "Drivers may not park within 10 feet of a fire hydrant, so that firefighters have quick access in an emergency.",
    S4d, 37)

add("How close to a stop sign or a pedestrian safety zone is parking prohibited?",
    {"A": "Within 10 feet", "B": "Within 15 feet", "C": "Within 25 feet", "D": "Within 50 feet"}, "C",
    "Parking is prohibited within 25 feet of a stop sign and within 25 feet of a pedestrian safety zone, so that visibility is not blocked.",
    S4d, 37)

add("How far from the curb may a legally parked vehicle be, at most?",
    {"A": "No more than 1 foot", "B": "No more than 3 feet", "C": "No more than 6 feet", "D": "There is no limit"}, "A",
    "A parked vehicle may not be more than one foot from the curb.",
    S4d, 37)

add("When parking on a hill, which way should you turn your wheels?",
    {"A": "Straight ahead, regardless of the slope", "B": "Sharply toward the side of the road or curb, so the vehicle rolls away from traffic if it moves", "C": "Away from the curb, toward the travel lane", "D": "It does not matter which way the wheels point"},
    "B",
    "When parking on a hill, turn your wheels sharply toward the side of the road or curb so that if the vehicle starts to roll, it rolls away from traffic.",
    S4d, 37)

S4e = "Lights, Horn, and Turn Signals"

add("When must you legally turn on your headlights, according to the manual's rule linking them to another vehicle control?",
    {"A": "Whenever your windshield wipers are on", "B": "Only after 9 p.m.", "C": "Only in a designated headlight zone", "D": "Headlights are never legally required"},
    "A",
    "It's the law: if you turn on your windshield wipers because of rain or snow, you must also turn on your headlights.",
    S4e, 38)

add("At about what point should you dim your high beams for an oncoming vehicle?",
    {"A": "When it is directly beside you", "B": "When you are within about one block of it", "C": "Only if the other driver flashes first", "D": "High beams never need to be dimmed"},
    "B",
    "Dim your high beams whenever you come within about a one-block distance of an oncoming vehicle.",
    S4e, 38)

add("If an oncoming driver's high beams are blinding you and they do not dim after you flash your own lights, what should you do?",
    {"A": "Stare directly at their headlights to signal your displeasure", "B": "Look toward the right side of the road instead of at their headlights", "C": "Turn your own headlights off completely", "D": "Stop your vehicle in the roadway"},
    "B",
    "If flashing your lights does not get the other driver to dim their high beams, look toward the right side of the road to avoid being blinded and stay on course using the edge of the road as a guide.",
    S4e, 38)

add("About how far ahead can your high-beam headlights typically let you see at night?",
    {"A": "About 100 feet", "B": "About 200 feet", "C": "About 400 feet", "D": "About 1,000 feet"}, "C",
    "High-beam headlights typically let you see about 400 feet ahead, meaning you should drive at a speed that allows you to stop within that distance, or about 50 mph.",
    S4e, 38)

add("How many seconds before making a turn or lane change should you signal, according to the manual?",
    {"A": "At least 1 second", "B": "At least 3 seconds", "C": "At least 10 seconds", "D": "Signaling time is not specified"},
    "B",
    "You should try to signal at least three seconds before you make your move, giving other drivers time to react.",
    S4e, 38)

add("If you must slow down or stop somewhere another driver would not expect it, what should you do with your brake pedal?",
    {"A": "Nothing extra is needed beyond normal braking", "B": "Tap it quickly three or four times to alert following drivers", "C": "Hold it down firmly the entire time", "D": "Pump it once slowly"},
    "B",
    "Tap your brake pedal quickly three or four times to let drivers behind you know you are about to slow down in an unexpected spot.",
    S4e, 38)

S4f = "Vehicle Emergencies and Collisions"

add("If your brakes fail, what is the first thing the manual recommends trying?",
    {"A": "Turn off the engine immediately", "B": "Pump the brake pedal several times to build up pressure", "C": "Steer directly into a guardrail", "D": "Shift into park while moving"},
    "B",
    "If your brakes stop working, first pump the brake pedal several times, which can often build up enough pressure to stop the vehicle.",
    S4f, 39)

add("If your vehicle has ABS and you need to make an emergency stop, what should you do with the brake pedal?",
    {"A": "Pump it rapidly", "B": "Press down firmly and hold it, even if you feel it pushing back", "C": "Tap it lightly and repeatedly", "D": "Avoid the brake and steer only"},
    "B",
    "With ABS, press the brake pedal firmly and keep pressing; you may feel it push back, but the system needs continuous pressure to work.",
    S4f, 40)

add("Without ABS, what should you do if your brakes lock up during a hard stop?",
    {"A": "Continue pressing as hard as possible", "B": "Quickly let up on the brake, then reapply once the vehicle stops skidding", "C": "Steer sharply left", "D": "Turn off the engine"},
    "B",
    "Without ABS, if the brakes lock up and the vehicle starts to skid, quickly let up on the brake pedal, then push down again once it stops skidding, repeating as needed.",
    S4f, 40)

add("If your vehicle starts to skid, in which direction should you steer?",
    {"A": "Away from the direction of the skid", "B": "In the direction you want the vehicle to go, correcting as it straightens", "C": "Keep the wheel perfectly straight and never turn it", "D": "Turn the wheel as far as it will go, in either direction"},
    "B",
    "If your vehicle begins to skid, steer in the direction you want the vehicle to go, then straighten out and correct again if it starts to swing the other way.",
    S4f, 40)

add("According to the manual, which is generally preferable when facing an unavoidable crash?",
    {"A": "Running off the road rather than crashing head-on into another vehicle", "B": "A head-on crash rather than leaving the roadway", "C": "Braking hard and accepting whatever happens", "D": "Steering into the vehicle you are trying to avoid"},
    "A",
    "It is generally better to run off the road than to crash head-on into another vehicle.",
    S4f, 40)

add("What must you do if you are involved in a crash that results in an injury or death?",
    {"A": "Leave the scene and report it online later", "B": "Stop and remain until police have obtained the information they need", "C": "Only stop if your vehicle is damaged", "D": "Move your vehicle immediately, regardless of injuries"},
    "B",
    "It is a crime to leave the scene of a crash involving an injury or death before police have talked to you and gathered the necessary information.",
    S4f, 41)

add("If you hit a parked vehicle and cannot locate the owner, what should you do?",
    {"A": "Drive away; nothing further is required", "B": "Leave a note with the date, time, and how you can be reached", "C": "Wait exactly 10 minutes, then leave without a note", "D": "Only report it if the damage exceeds $500"},
    "B",
    "If you cannot find the owner of a parked vehicle you hit, leave a visible note with the date, time, and how you can be reached, and report the accident to the police.",
    S4f, 41)

add("What information must drivers involved in a crash exchange with each other?",
    {"A": "Only their names", "B": "Name, address, driver's license number, vehicle information, and insurance information", "C": "Only insurance company names", "D": "No exchange is legally required"},
    "B",
    "Drivers involved in a crash must exchange names, addresses, driver's license numbers, vehicle information, and insurance company and policy information.",
    S4f, 41)

# ============================================================
# CHAPTER 5: KNOW THE ROAD -- pavement markings, signals, signs
# (~29 Qs, includes SVG sign questions)
# ============================================================
S5a = "Pavement Markings"

add("What do dashed white lines between lanes moving in the same direction indicate?",
    {"A": "You may cross to change lanes if it is safe to do so", "B": "Lane changing is prohibited", "C": "The lane ends ahead", "D": "You must reduce your speed"},
    "A",
    "Dashed white lines between lanes moving the same direction show that you may cross to change lanes when it is safe.",
    S5a, 43)

add("A solid double yellow line down the center of a two-way road generally means what?",
    {"A": "Passing is allowed on either side", "B": "No passing on either side, except to turn left into or out of a driveway, alley, or street", "C": "The lane is closed ahead", "D": "It marks a bicycle lane"},
    "B",
    "Solid double yellow lines mark a no-passing center line, though you may still cross them to make a left turn to or from an alley, private road, driveway, or street.",
    S5a, 44)

add("What does a dashed yellow line running alongside a solid yellow line indicate?",
    {"A": "Passing is permitted on the side with the broken line, but not on the solid-line side", "B": "Passing is prohibited on both sides", "C": "The road becomes one-way ahead", "D": "It marks the edge of the pavement"},
    "A",
    "A dashed yellow line alongside a solid yellow line means passing is permitted only from the side with the broken line, not the side with the solid line.",
    S5a, 44)

add("A white diamond symbol painted on a lane, paired with a sign reading 'HOV,' indicates what kind of lane?",
    {"A": "A lane reserved for high-occupancy vehicles carrying a minimum number of people", "B": "A lane reserved for hybrid vehicles only", "C": "A lane for highway on-ramps", "D": "A lane reserved for heavy vehicles only"},
    "A",
    "HOV stands for 'high occupancy vehicles'; the diamond-shaped marker indicates a lane reserved for vehicles carrying at least the number of people posted on nearby signs.",
    S5a, 43)

add("A shared center lane marked with left-turn arrows pointing in both directions is used for what?",
    {"A": "Passing slower traffic only", "B": "Left turns (or U-turns where permitted) by traffic from either direction", "C": "Parking during off-peak hours", "D": "Bicycle traffic only"},
    "B",
    "A shared center lane is reserved for left turns, or U-turns where permitted, and can be used by vehicles traveling in either direction.",
    S5a, 44)

add("What does a bicycle 'sharrow' marking -- two chevrons painted above a bicycle symbol -- indicate?",
    {"A": "Bicycles are prohibited on this road", "B": "The lane is shared by vehicle and bicycle traffic", "C": "A dedicated bike lane begins here", "D": "A bicycle repair station is nearby"},
    "B",
    "A bicycle sharrow indicates that the travel lane is shared by vehicle and bicycle traffic, serving as an added reminder to watch for cyclists.",
    S5a, 44)

add("Over a reversible lane, what does a steady red 'X' signal mean?",
    {"A": "You may use the lane immediately", "B": "You may not use the lane", "C": "The lane is for turning only", "D": "The lane's direction is about to change; move out of it soon"},
    "B",
    "A red X above a reversible lane means that lane may not be used in that direction at that time; a green arrow means you may use it.",
    S5a, 44)

S5b = "Traffic Signals"

add("What must you do if you are already in an intersection when the light turns yellow?",
    {"A": "Stop immediately, even inside the intersection", "B": "Continue cautiously through the intersection rather than stopping abruptly", "C": "Reverse out of the intersection", "D": "Wait for the light to turn green again"},
    "B",
    "If you are already in the intersection when the yellow light appears, continue cautiously through rather than stopping abruptly, which can cause a collision.",
    S5b, 45)

add("What does a flashing red traffic light mean?",
    {"A": "Proceed with caution without stopping", "B": "The same as a stop sign: come to a full stop, then proceed when safe", "C": "The signal is broken and should be ignored", "D": "Only pedestrians must stop"},
    "B",
    "A flashing red traffic light means the same as a stop sign -- you must come to a full stop and may proceed only when it is safe.",
    S5b, 45)

add("What does a flashing yellow traffic light mean?",
    {"A": "Stop completely before proceeding", "B": "Slow down and proceed with caution", "C": "The signal has failed; treat it as a four-way stop", "D": "Only left turns are permitted"},
    "B",
    "A flashing yellow traffic light means you should slow down and proceed with caution -- it does not require a full stop.",
    S5b, 45)

add("What does a steady green traffic light allow a driver turning left to do?",
    {"A": "Turn left immediately regardless of oncoming traffic", "B": "Turn left only when it is safe to do so, yielding to oncoming traffic", "C": "Turning left on a steady green is never allowed", "D": "Wait for a green arrow only"},
    "B",
    "On a steady green light, a driver may turn left, but only when it is safe to do so and after yielding to oncoming traffic going straight.",
    S5b, 45)

add("What does a steady red arrow signal require a driver to do?",
    {"A": "Proceed cautiously in the arrow's direction", "B": "Stop and not go in the arrow's direction until it changes to green", "C": "Turn only if no other vehicles are visible", "D": "Treat it exactly like a flashing yellow arrow"},
    "B",
    "A red arrow means you must stop and may not go in that direction until the arrow turns off and a green arrow or light appears.",
    S5b, 45)

add("A yellow arrow signal means what for a driver turning in that direction?",
    {"A": "The protection of the green arrow is ending; prepare to stop", "B": "It is now safe to speed through the turn", "C": "The arrow signal is malfunctioning", "D": "Turning is now prohibited entirely"},
    "A",
    "A yellow arrow means the protected green-arrow turn is ending, so a driver turning in that direction should prepare to stop.",
    S5b, 45)

add("At a High-Intensity Activated crossWalK (HAWK) pedestrian signal showing solid red, what must drivers do?",
    {"A": "Proceed with caution", "B": "Come to a complete stop while the pedestrian is crossing", "C": "Only slow down slightly", "D": "The solid red phase does not apply to drivers"},
    "B",
    "A solid red HAWK signal means pedestrians are in the crosswalk, and drivers must come to a complete stop.",
    S5b, 45, sign="hawk_red")

add("At a HAWK pedestrian signal, what does a flashing red phase mean for drivers?",
    {"A": "Stop, but you may proceed once pedestrians have cleared the crosswalk", "B": "Proceed immediately without stopping", "C": "The signal is now permanently dark", "D": "Only bicycles must stop"},
    "A",
    "A flashing red HAWK signal means the signal is about to deactivate: drivers must stop but may proceed once pedestrians have cleared the crosswalk.",
    S5b, 45, sign="hawk_flash_red")

S5c = "Traffic Sign Shapes and Colors"

add("What does an octagon-shaped traffic sign always mean?",
    {"A": "Yield", "B": "Stop", "C": "Railroad crossing ahead", "D": "School zone"}, "B",
    "The octagon (eight-sided) shape always means stop; it is used only for stop signs.",
    S5c, 46, sign="octagon_shape")

add("What does a downward-pointing red triangle sign mean?",
    {"A": "Stop", "B": "Slow down and yield the right-of-way, stopping if necessary", "C": "No U-turn", "D": "Railroad crossing"}, "B",
    "A triangular sign means yield: slow down to a speed reasonable for conditions and yield the right-of-way, stopping if necessary.",
    S5c, 46, sign="triangle_shape")

add("A diamond-shaped sign is generally used for what type of message?",
    {"A": "Regulatory rules, like speed limits", "B": "Warnings of special conditions or hazards ahead", "C": "Guide information, like mileage to a city", "D": "Service information, like gas stations"},
    "B",
    "Diamond-shaped signs warn drivers of special conditions or hazards ahead and call for caution and readiness to slow or stop.",
    S5c, 46, sign="diamond_shape")

add("What does a pentagon-shaped sign indicate?",
    {"A": "A railroad crossing", "B": "A school zone or school crossing", "C": "A hospital zone", "D": "A no-passing zone"}, "B",
    "The pentagon (five-sided) shape is used to mark school zones and warn drivers about school crossings.",
    S5c, 46, sign="pentagon_shape")

add("A round, circular traffic sign is generally used to indicate what?",
    {"A": "A speed limit", "B": "A railroad crossing ahead", "C": "A hospital", "D": "A rest area"}, "B",
    "A circular sign indicates that you are approaching a railroad crossing; slow down and look and listen for trains.",
    S5c, 46, sign="circle_shape")

add("What color are all regulatory signs that carry a red background, such as STOP, YIELD, or WRONG WAY?",
    {"A": "They are always red", "B": "They are always yellow", "C": "They are always green", "D": "They are always brown"}, "A",
    "All red signs -- such as STOP, YIELD, DO NOT ENTER, and WRONG WAY -- are regulatory signs that must be obeyed.",
    S5c, 47)

add("Which color is used for guide signs that tell you where you are, which way to go, and the distance?",
    {"A": "Yellow", "B": "Orange", "C": "Green", "D": "Brown"}, "C",
    "Green is used for guide signs, which tell you where you are, which way to go, and the distance to your destination.",
    S5c, 47)

add("Which color is used for warning signs that alert you to dangers from road construction or maintenance projects?",
    {"A": "Orange", "B": "Blue", "C": "Brown", "D": "White"}, "A",
    "Orange is used for warning signs related to construction and maintenance projects, alerting drivers to possible dangers ahead.",
    S5c, 47)

add("Which color sign guides you to a service such as a rest area, gas station, or hospital?",
    {"A": "Green", "B": "Blue", "C": "Brown", "D": "Yellow"}, "B",
    "Blue is used for service signs, which show the locations of services such as rest areas, gas stations, campgrounds, and hospitals.",
    S5c, 51)

add("Which color sign is used specifically for parks and recreation areas?",
    {"A": "Green", "B": "Blue", "C": "Brown", "D": "Orange"}, "C",
    "Brown is used for signs that guide drivers to parks and recreational areas.",
    S5c, 51)

S5d = "Regulatory Signs"

add("What does this sign mean?",
    {"A": "Yield ahead", "B": "Stop and come to a full and complete stop", "C": "No passing zone begins", "D": "Speed limit reduced ahead"}, "B",
    "A stop sign is eight-sided, red with white letters, and requires a full and complete stop, waiting until crossing traffic and pedestrians have cleared before pulling forward.",
    S5d, 47, sign="stop_sign")

add("What does this sign mean?",
    {"A": "Slow down and yield the right-of-way to traffic in the road you are entering", "B": "Come to a complete stop at all times", "C": "No U-turn permitted", "D": "One-way traffic ahead"}, "A",
    "A yield sign is a downward-pointing red-and-white triangle meaning you must slow down and yield the right-of-way, stopping if necessary.",
    S5d, 47, sign="yield_sign_reg")

add("What does this sign mean?",
    {"A": "One-way traffic in the direction shown", "B": "You may not enter this roadway from this direction", "C": "Speed limit ahead", "D": "Detour route begins"}, "B",
    "A square sign with a white horizontal bar on a red circle is a Do Not Enter sign, marking roadway openings such as wrong-direction exit ramps that you must not enter.",
    S5d, 47, sign="do_not_enter")

add("What does this sign mean?",
    {"A": "You are traveling against the flow of traffic and must turn around", "B": "The road ahead is closed for construction", "C": "A one-way street begins ahead", "D": "Passing is not allowed on this road"}, "A",
    "A Wrong Way sign identifies a one-way street, ramp, or the wrong side of a divided highway; do not drive past it -- turn around.",
    S5d, 47, sign="wrongway_reg")

add("What does this sign mean?",
    {"A": "U-turns are prohibited here", "B": "Left turns are prohibited here", "C": "This is a two-way street", "D": "Divided highway begins"}, "A",
    "A No U-Turn sign prohibits making a U-turn at that location, and is especially posted where divided highways or expressways have an opening to the other side.",
    S5d, 48, sign="no_uturn")

add("This sign at a traffic island or median tells drivers to do what?",
    {"A": "Stop before the obstruction", "B": "Keep to the side indicated by the arrow", "C": "Merge left immediately", "D": "The road narrows to one lane ahead"}, "B",
    "A Keep Right sign tells you where to drive as you approach a traffic island, median, or other obstruction in the roadway -- you must drive to the side indicated by the arrow.",
    S5d, 48, sign="keep_right_reg")

add("What does this sign indicate?",
    {"A": "Parking is reserved for vehicles with disabled parking privileges", "B": "This is a passenger loading zone only", "C": "No parking at any time", "D": "This is a taxi stand"}, "A",
    "A disabled parking sign marks a space reserved for individuals with disabled parking privileges.",
    S5d, 48, sign="disabled_parking")

add("What does this sign indicate?",
    {"A": "The recommended speed on a curve", "B": "The maximum speed that should be driven on this roadway", "C": "The minimum speed required on this roadway", "D": "The distance to the next town"}, "B",
    "A speed limit sign shows the maximum speed that should be driven on that roadway.",
    S5d, 48, sign="speed_limit_35")

S5e = "Warning Signs"

add("What does this sign warn drivers to do?",
    {"A": "Slow down; a traffic signal is ahead", "B": "Prepare for a railroad crossing", "C": "Expect a reduction in lanes", "D": "Watch for a school zone"}, "A",
    "A Signal Ahead warning sign tells drivers that a traffic signal is ahead and to slow down and prepare to stop.",
    S5e, 49, sign="signal_ahead")

add("What does this sign warn drivers about?",
    {"A": "A school zone ahead", "B": "A reduction in the number of travel lanes ahead", "C": "A divided highway begins", "D": "The road becomes a dead end"}, "B",
    "This sign, used on multi-lane highways, warns of a reduction in the number of travel lanes ahead and to be prepared to change lanes or let others merge.",
    S5e, 49, sign="lane_reduction")

add("What does this sign warn about?",
    {"A": "A pedestrian crossing ahead", "B": "A bicycle lane begins", "C": "A parking area ahead", "D": "A hospital zone"}, "A",
    "This sign warns drivers to watch for people crossing and be prepared to slow down and stop; it may include an arrow plaque marking the exact crossing location.",
    S5e, 49, sign="pedestrian_crossing")

add("What does this sign indicate about the roadway ahead?",
    {"A": "A divided highway begins", "B": "You are leaving a divided roadway and entering a two-way road", "C": "The road ends ahead", "D": "A one-way street begins"}, "B",
    "This sign tells drivers that they are leaving a divided roadway and will be driving on a two-way road, where oncoming traffic may be present.",
    S5e, 49, sign="two_way_ahead")

add("What does this sign warn about?",
    {"A": "School grounds are nearby; watch for children", "B": "A hospital zone ahead", "C": "A playground with no road access", "D": "A speed bump ahead"}, "A",
    "A School Zone sign warns that school grounds are nearby and to watch for children crossing or playing, being ready to stop and obey any crossing guard.",
    S5e, 49, sign="school_zone")

add("What does this sign warn drivers to do?",
    {"A": "Reduce speed because the pavement can be slippery when wet", "B": "Prepare for gravel on the roadway", "C": "Expect flooding ahead", "D": "Prepare for a steep hill"}, "A",
    "This sign warns that the pavement may be slippery when wet, so drivers should reduce speed and avoid hard braking or sudden direction changes.",
    S5e, 49, sign="slippery_wet")

add("What does this sign warn drivers about?",
    {"A": "A stop sign is ahead", "B": "A yield sign is ahead", "C": "A merge is ahead", "D": "A speed limit change is ahead"}, "A",
    "A Stop Ahead sign warns that a stop sign is coming up, so drivers should slow down and prepare to stop.",
    S5e, 49, sign="stop_ahead")

add("What does this sign warn drivers about?",
    {"A": "Two lanes of traffic are about to become one", "B": "A divided highway begins", "C": "The speed limit increases ahead", "D": "A rest area is ahead"}, "A",
    "A Merge sign warns that two lanes of traffic are about to become one, and drivers in both lanes are responsible for merging smoothly.",
    S5e, 49, sign="merge_sign")

add("What does this sign warn drivers about?",
    {"A": "The highway ahead splits into two one-way roadways divided by a median", "B": "The road ends in a T-intersection", "C": "A one-way street begins", "D": "Two lanes merge into one"}, "A",
    "A Divided Highway Begins sign warns that the road ahead splits into two separate one-way roadways divided by a median or divider; keep right.",
    S5e, 50, sign="divided_hwy_begins")

add("What does this sign indicate?",
    {"A": "You are approaching a curve and should reduce speed", "B": "There is a bridge closure ahead", "C": "You are entering a residential zone", "D": "A merge lane ends ahead"}, "A",
    "This curve warning sign tells drivers the road changes direction ahead, alerting them to slow down for a sharp curve or narrowing road.",
    S5e, 50, sign="curve_right")

S5f = "Guide and Work Zone Signs"

add("What does this sign tell drivers?",
    {"A": "An alternate route has been established because a road ahead is closed", "B": "You are entering a school zone", "C": "This is a scenic route", "D": "A toll booth is ahead"}, "A",
    "A Detour sign marks the beginning of an alternate route established because a road ahead has been closed.",
    S5f, 51, sign="detour_sign")

add("What does this sign warn drivers about?",
    {"A": "A flag person ahead is directing traffic through a work zone", "B": "A pedestrian crossing ahead", "C": "A school crossing guard ahead", "D": "A construction detour with no worker present"}, "A",
    "A Flag Person sign warns that a flagger is ahead directing traffic through a work zone; drivers must always follow the flagger's directions.",
    S5f, 51, sign="flag_person_reg")

add("What does this sign warn drivers about?",
    {"A": "You are approaching a railroad crossing", "B": "You are approaching a bridge", "C": "You are approaching a tunnel", "D": "You are approaching a weigh station"}, "A",
    "This round yellow sign with a black RR and an X symbol is placed along the road to warn drivers that a railroad crossing lies ahead.",
    S5f, 52, sign="rr_round_warning")

add("What does the white, X-shaped 'crossbuck' sign at a railroad crossing require drivers to do?",
    {"A": "Speed up to clear the crossing before a train arrives", "B": "Yield to any approaching train, the same as a yield sign", "C": "It is purely informational and requires no action", "D": "Stop only if a train is visible"},
    "B",
    "The railroad crossbuck sign has the same meaning as a yield sign -- drivers must yield to any crossing train.",
    S5f, 52, sign="rr_crossbuck")

add("At a railroad crossing with gates and flashing lights, what must a driver do when the lights begin to flash?",
    {"A": "Speed up to cross before the gate lowers", "B": "Stop and remain stopped until the gates rise and the lights stop flashing", "C": "Drive around the lowered gate if no train is visible", "D": "Only bicycles are required to stop"},
    "B",
    "When gate lights begin to flash, drivers must stop and remain stopped until the gates are raised and the lights stop flashing; never attempt to drive around a lowered gate.",
    S5f, 52, sign="rr_gate")

# Final proportional additions to round out coverage (right-of-way & GDL emphasis)

add("For how long after receiving a motorcycle endorsement must a 16- or 17-year-old avoid carrying a passenger on a motorcycle?",
    {"A": "1 month", "B": "6 months", "C": "1 year", "D": "There is no such restriction"}, "B",
    "Learner's permit holders and 16- or 17-year-old drivers may not transport a passenger on a motorcycle for six months after receiving a motorcycle endorsement.",
    S1, 8)

add("What must a driver do before opening a vehicle door on the traffic side of the street?",
    {"A": "Nothing extra is required", "B": "Check to the sides and rear for approaching traffic, cyclists, and pedestrians", "C": "Only check the mirror on that side", "D": "Sound the horn before opening the door"},
    "B",
    "Do not open a vehicle door if it hits or gets in the way of a pedestrian, bicyclist, or other moving traffic -- check carefully before opening the door on the traffic side.",
    S3c, 17)

add("What is the recommended way to safely merge into traffic from an entrance ramp, according to the manual?",
    {"A": "Stop at the end of the ramp and wait for a large gap", "B": "Use the ramp to build up to the speed of traffic before merging", "C": "Merge at a slower speed than traffic and let others adjust", "D": "Cross directly to the leftmost lane immediately"},
    "B",
    "Use the entrance ramp to reach the speed of other vehicles before merging; stopping at the end of the ramp does not leave enough room to get up to traffic speed.",
    S3h, 20)

add("According to the manual, texting while driving is dangerous mainly because it does what?",
    {"A": "It only distracts your hands, not your eyes", "B": "It takes your eyes off the road and eliminates time needed to avoid a crash", "C": "It has no real effect on crash risk", "D": "It is only dangerous at highway speeds"},
    "B",
    "Texting is identified as a major cause of crashes because it takes the driver's eyes off the road and removes the time needed to avoid a collision.",
    "Teen-Parent Driver Agreement", 30)

add("What must supervised teen drivers do regarding their driving route before getting behind the wheel, under the Teen-Parent Driving Agreement?",
    {"A": "Nothing; routes do not need approval", "B": "Get permission from the supervising adult and agree on route, destination, and time of return", "C": "File a route plan with the DMV", "D": "Only inform a friend of their plans"},
    "B",
    "Under the Teen-Parent Driving Agreement, the teen must get permission from the supervising adult and agree on the driving route, destination, and time of return before every trip.",
    "Teen-Parent Driver Obligations", 31)

json.dump(Q, open("questions.json", "w"), indent=1, ensure_ascii=True)
print(f"Wrote {len(Q)} questions to questions.json")
