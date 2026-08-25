# Typical Walking Cycle vs. MS-Related Foot Drop

This is a simplified comparison of what one leg may do during a walking cycle. A walking cycle begins when one foot contacts the ground and ends when the same foot contacts the ground again.

> [!IMPORTANT]
> MS affects people differently. Foot drop may appear along with fatigue, weakness, stiffness, spasticity, balance problems, or sensory changes. The diagram shows a possible foot-drop pattern, not the walking pattern of every person with MS.

```mermaid
flowchart TB
    subgraph T["Typical walking cycle"]
        direction LR
        T1["1. Initial contact<br/>Heel usually contacts the ground first<br/>Foot is near a neutral position"]
        T2["2. Loading and stance<br/>Foot lowers under control<br/>Body moves forward over the planted foot"]
        T3["3. Push-off<br/>Heel rises<br/>Forefoot and toes help push the body forward"]
        T4["4. Early swing<br/>Foot leaves the ground<br/>Ankle begins lifting the toes"]
        T5["5. Mid-swing<br/>Toes stay lifted enough<br/>to clear the ground"]
        T6["6. Late swing<br/>Leg moves forward<br/>Foot prepares for the next heel contact"]

        T1 --> T2 --> T3 --> T4 --> T5 --> T6 --> T1
    end

    subgraph F["Possible walking cycle with MS-related foot drop"]
        direction LR
        F1["1. Initial contact<br/>Foot may land flatter or forefoot-first<br/>It may slap down after contact"]
        F2["2. Loading and stance<br/>Weight moves onto the leg<br/>Other MS symptoms may also affect stability"]
        F3["3. Push-off<br/>Heel rises and the foot leaves the ground<br/>Push-off may also be affected by weakness"]
        F4["4. Early swing<br/>Dorsiflexor muscles may not lift<br/>the front of the foot enough"]
        F5["5. Mid-swing — main foot-drop problem<br/>Reduced toe clearance<br/>Toe may drag or catch the ground"]
        F6["6. Late swing and compensation<br/>Foot may remain pointed downward<br/>Person may lift the knee higher or swing the leg outward"]

        F1 --> F2 --> F3 --> F4 --> F5 --> F6 --> F1
    end

    T4 -. "Compare swing" .-> F4
    T5 -. "Compare toe clearance" .-> F5
    T6 -. "Compare foot position" .-> F6
```

## Main Difference

During a typical swing phase, the ankle **dorsiflexes**, meaning the front of the foot lifts toward the shin. This helps the toes clear the ground. With foot drop, that upward movement is reduced or poorly timed, so the toes may drag or catch.

Some people compensate by lifting the knee and hip higher than usual (a **steppage gait**) or by swinging the leg outward. These movements may help the foot clear the ground, but they can make walking less efficient. A person may also land with a flatter foot or experience a foot slap instead of a controlled heel-to-foot lowering.

## Relevance to the Foot-Drop Project

For a device intended to help lift the foot, the most important assistance window is generally:

```mermaid
flowchart LR
    A["Toe-off<br/>Foot leaves ground"] --> B["Early swing<br/>Begin lifting front of foot"] --> C["Mid-swing<br/>Maintain toe clearance"] --> D["Late swing<br/>Prepare for contact"] --> E["Initial contact<br/>Allow controlled landing"]
```

This does **not** mean a motor should pull continuously. A future powered prototype would need to identify when swing begins, provide limited and controlled assistance, and release or reduce assistance before the next stance phase. This timing should first be tested on a model or bench setup, not directly on a person.

## Key Terms

- **Stance phase:** The period when the foot is touching the ground.
- **Swing phase:** The period when the foot is moving through the air.
- **Dorsiflexion:** Lifting the front of the foot toward the shin.
- **Plantarflexion:** Pointing the foot and toes downward.
- **Toe clearance:** The space between the toes or shoe and the ground during swing.
- **Foot slap:** The forefoot lowers rapidly after the heel contacts the ground because the ankle is not controlling the motion well.
- **Steppage gait:** Lifting the hip and knee higher to help a dropped foot clear the ground.

## Sources

- [MS Trust — Walking difficulties](https://mstrust.org.uk/a-z/walking-difficulties)
- [NHS — Foot drop](https://www.nhs.uk/conditions/foot-drop/)
- [Brockett and Chapman — Biomechanics of the ankle](https://pmc.ncbi.nlm.nih.gov/articles/PMC4994968/)
- [Nagano et al. — Minimum foot clearance measurement](https://pmc.ncbi.nlm.nih.gov/articles/PMC8535485/)
