# Delete Competition

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition`\
> **Menu:** School > Student Activities > Competitions\
> **Actor:** user in group `School Competition — User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** Document number is still **/** (not yet generated).
- **Access:** User is in group `School Competition — User`.

## Flow

1. Open the **School > Student Activities > Competitions** menu.
2. Select one or more records to delete (check the checkbox).
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The selected records, with their participant lines, are permanently removed from the
  system.
