# Create Competition

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition`\
> **Menu:** School > Student Activities > Competitions\
> **Actor:** user in group `School Competition — User`\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** A School, a Competition Level and at least one Student exist.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group (needed later by `04-confirm`).
- **Access:** User is in group `School Competition — User`.

## Flow

1. Open the **School > Student Activities > Competitions** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **School** _(required)_: Select the school whose students join the competition.
   - **Talent Type** _(required)_: Select **Academic** or **Non-Academic**.
   - **Level** _(required)_: Select the level of the competition, e.g. "City".
   - **Organizer**: Select the partner that organizes the competition.
   - **Start Date** _(required)_: Defaults to today's date. Change if needed.
   - **End Date** _(required)_: Defaults to today's date. It cannot be before the
     **Start Date**.
   - **Location**: The place where the competition is held.
   - **Academic Year**: Optional academic year of the competition.
4. Open the **Participants** tab and click **Add a line**.
   - **Student** _(required)_: Select the student who takes part. A student can be added
     only once per competition.
   - **Homeroom**: Automatically filled from the student's active enrollment when the
     student is chosen. It stays as it is when the student changes class later.
   - **Achievement**: The result, e.g. "Gold Medal".
   - **Rank**: The final rank.
   - **Certificate**: Upload the certificate file.
   - **Notes**: Optional remarks.
5. Click **Save**.

## Post-Condition

- A new record is created in **Draft** status.
