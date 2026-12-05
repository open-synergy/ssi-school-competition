# Confirm Competition

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition`\
> **Menu:** School > Student Activities > Competitions\
> **Actor:** user in group `School Competition — User`\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** The competition has at least one participant line.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group `School Competition — User`.

## Flow

1. Open the **School > Student Activities > Competitions** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created for each approver level defined by the approval template.
