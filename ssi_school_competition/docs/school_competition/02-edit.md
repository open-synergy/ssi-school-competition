# Edit Competition

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition`\
> **Menu:** School > Student Activities > Competitions\
> **Actor:** user in group `School Competition — User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**. The header fields and the participant lines are
  read-only in every other status.
- **Access:** User is in group `School Competition — User`.

## Flow

1. Open the **School > Student Activities > Competitions** menu.
2. Find and open the record to edit.
3. Change the required fields.
4. Click **Save**.

## Post-Condition

- The record is updated with the new values.
