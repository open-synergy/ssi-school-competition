# Delete Competition Level

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition_level`\
> **Menu:** School > Configuration > Competition > Competition Levels\
> **Actor:** user in group `Competition Level`\
> **Requires:** `01-create`

## Pre-Condition

- **Data:** No Competition uses this level (deleting a level still referenced by a
  competition is rejected by the database). Archive the level instead if it is in use.
- **Access:** User is in group `Competition Level`.

## Flow

1. Open the **School > Configuration > Competition > Competition Levels** menu.
2. Open the record to delete.
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The record is permanently removed from the system.
