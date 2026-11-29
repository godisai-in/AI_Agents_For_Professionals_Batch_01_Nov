---
name: frontend-design
description: Design user flows, screen layout, visual style, interaction and accessibility before UI code is written, or critique an existing screen. Use for new pages, components, redesigns and UX reviews. Not for wiring logic or fixing non-visual bugs.
---

# Frontend design

Design for the user's task first, appearance second. If `frontend/DESIGN.md` exists, follow it.

## Workflow
1. **User and task:** who is here, what they came to do, the one primary action.
2. **Flow:** steps from entry to done, including cancel and recovery.
3. **Hierarchy:** order content by importance; sketch the layout in text for mobile, then desktop.
4. **States:** loading, empty, error, success, disabled, long content, no permission.
5. **Visual system:** reuse tokens and components before adding any.
6. **Review** against the checklist.

## Visual rules
- One clear art direction. At most two typefaces and one accent colour.
- Body text 16px or larger, line height 1.5 to 1.65, 45 to 75 characters per line.
- 4px spacing grid; more space between groups than within them.
- Motion 150 to 250ms, ease-out, transform and opacity only; honour reduced motion.
- Copy names the thing and the action ("Publish post", not "Submit"). No invented data.

## Accessibility and responsiveness
- Text contrast at least 4.5:1. Colour is never the only signal.
- Fully usable by keyboard with visible focus.
- Inputs have labels; errors say what happened and how to fix it.
- Touch targets at least 44px. Works at 390px and 1440px without horizontal scroll.

## Output
```
## User and primary action
## Flow
## Layout (mobile, desktop)
## States
## Components and tokens (reused | new, with reason)
## Accessibility notes and open questions
```
For a critique, list findings by severity: what is wrong, who it affects, the fix.
