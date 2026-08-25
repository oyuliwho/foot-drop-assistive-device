# MS-Related Foot Drop and the Project Problem Definition

**Research date:** 2026-08-21  
**Purpose:** establish a shared, plain-language understanding of MS-related foot drop before selecting or evaluating a design.

> [!IMPORTANT]
> This is background for an engineering project, not medical advice. Foot drop has different causes and affects people differently. A prototype from this project must not be presented as treating MS or as medically safe or effective for a person.

## Foot Drop in Plain Language

Foot drop (also called *dropped foot*) is difficulty lifting the front of the foot and toes. It is a **symptom**, not a diagnosis or a disease. During a step, the foot should lift enough for the toes to clear the ground. With foot drop, the front of the foot may hang downward, drag, catch, or land with a slap. This can change the way a person walks and increase the chance of tripping or falling.

Foot drop can have many causes, including a leg-nerve injury, problems in the brain or spinal cord, muscle weakness, or neurological conditions such as multiple sclerosis (MS). Therefore, not every person's foot drop has the same cause or should use the same solution.

## What Makes It MS-Related?

MS can disrupt nerve pathways between the brain and the legs. In MS-related foot drop, the ankle may be weak and/or the signals that coordinate the leg and ankle may not reach the muscles at the right time. As a result, the front of the foot may not lift to the needed angle while the leg swings forward.

### How exactly does MS cause foot drop?
Source: https://multiplesclerosisnewstoday.com/foot-drop-in-ms/

    In MS, the immune system erroneously attacks healthy parts of the brain and spinal cord, disrupting nerve communication. When the nerve pathways that control voluntary movement are damaged, the signals that activate the ankle and leg muscles may not travel correctly, leading to MS foot drop.

## Normal step VS foot drop
Source: https://multiplesclerosisnewstoday.com/foot-drop-in-ms/

    For example: During a normal step, the nervous system instructs key muscles, mainly the tibialis anterior muscle, to contract. This lifts the front part of the foot, allowing the foot to clear the ground as the leg swings forward.

    In MS, inflammatory damage to the brain and spinal cord can disrupt these signals. Foot drop occurs when the communication between the nervous system and the tibialis anterior muscle is affected. The result is a weak or inactive muscle that cannot lift the foot to the appropriate angle.
![picture](media/_Tibialis+Anterior+Muscle.webp)

## Normal Walking: Two Phases and Five Stages

![Diagram of the five stages of a normal walking cycle: heel strike, support, toe-off, leg lift, and swing](media/walking-stages.jpg)

A typical step repeats as a **gait cycle**. It has two main phases:

- **Stance phase (about 60%):** the foot is on the ground. It includes **heel strike** (heel lands), **support** (the body moves over the foot), and **toe-off** (the foot leaves the ground, toes last).
- **Swing phase (about 40%):** the foot is in the air. It includes **leg lift** and **swing**, when the leg moves forward for the next heel strike.

During swing, muscles on the front of the lower leg dorsiflex the ankle, lifting the toes toward the shin. This toe-lifting action provides ground clearance. In foot drop, this movement can be too weak or poorly timed, so the toes may drag or catch.

**Sources:** [TeachMeAnatomy — Walking and Gaits](https://teachmeanatomy.info/lower-limb/misc/walking-and-gaits/); [The 4 Stages of Walking video](https://www.youtube.com/watch?v=6MEunPE_HAM); the project author's research notes, *How do humans walk* (2026-08-23).

## A Simple Step-by-Step Explanation

1. **Toe-off:** The foot leaves the ground.
2. **Swing:** The leg moves forward through the air. Normally, the ankle lifts the front of the foot toward the shin. This is called **dorsiflexion**.
3. **Toe clearance:** Lifting the foot gives the toes enough space to pass over the ground.
4. **With foot drop:** The ankle does not lift enough, or does not lift at the correct time. The toes can drag or catch.
5. **Compensation:** A person may lift the knee higher, swing the leg outward, or change their posture to avoid catching the toe. These changes can require more effort and may add to fatigue.

## Why It Matters in Daily Life

Toe drag is especially challenging near stairs, curbs, grass, hills, uneven ground, and other obstacles. For the interviewee, whose interview informs this project, basic foot clearance is helped by her soft brace, but the brace wears out and does not fully address mobility on uneven or soft terrain. Her fatigue, knee/hip difficulty, and balance context also matter, but should not automatically be treated as one single device problem.

## Project Problem Definition

### Core functional problem

For a person with MS-related foot drop, insufficient or poorly timed ankle dorsiflexion during the swing phase can reduce toe clearance. The toes may drag or catch on the ground, increasing trip risk and making walking more effortful.

### Engineering opportunity for this project

> Explore a **non-clinical, bench-tested mechanism** that can lift the front of a shoe during the swing portion of a model walking cycle, then release or reduce assistance before the next stance phase.

This is intentionally narrower than “solve MS,” “solve all foot drop,” or “restore normal walking.” It identifies a mechanical function that can be tested without making medical claims.

### Initial design requirements to investigate

- Provide enough lift to improve toe clearance on a model.
- Activate and release at appropriate times in the gait cycle.
- Avoid continuous pulling that could interfere with standing or foot placement.
- Limit force, travel, and unexpected motion; include a safe release behavior.
- Avoid concentrated pressure and excessive bulk if the design ever progresses beyond a bench model.
- Measure repeatability, cable friction/slippage, lift amount, release behavior, and durability.

### What is out of scope for now

- Diagnosing foot drop or determining its cause.
- Treating MS, curing foot drop, or claiming fall prevention.
- Testing a powered device on a person.
- Assuming one design will solve fatigue, balance, hip weakness, knee weakness, uneven terrain, and sand mobility.

## Terms to Use Consistently

- **Dorsiflexion:** lifting the front of the foot toward the shin.
- **Plantarflexion:** pointing the foot and toes downward.
- **Swing phase:** the portion of a step when the foot is in the air.
- **Stance phase:** the portion of a step when the foot is on the ground.
- **Toe clearance:** the space between the toes/shoe and the ground during swing.
- **AFO (ankle-foot orthosis):** a brace that supports the ankle and foot.
- **FES (functional electrical stimulation):** clinically assessed electrical stimulation that can be used for some people with neurologically caused foot drop; it is not the same as this project's mechanical prototype.

## Sources

- [MS Trust — Foot drop](https://mstrust.org.uk/a-z/foot-drop): MS-specific cause, walking effects, compensations, AFOs, and FES.
- [NHS — Foot drop](https://www.nhs.uk/conditions/foot-drop/): general definition, multiple causes, and common treatments.
- [MS Trust — Treating walking difficulties with orthotics](https://mstrust.org.uk/news/expert/using-orthoses-improve-walking-difficulties): why MS-related walking difficulty may involve more than isolated ankle weakness.
- [the interviewee problem map](../notes/problem-definition/interviewee-problem-map.md): project-specific interview evidence and unanswered questions.
