# Frontend Design

Adapted from Anthropic's `frontend-design` skill (Apache 2.0) in https://github.com/anthropics/skills, fetched 2026-11-26 at the user's request. The substance is the original's; the framing is adjusted to this setup.

## When to use it

- Use this skill when you build a new web page or Space or reshape an existing one, such as a page on your site, a Space, or an artifact page.

- Do not use it as a reason to redesign something the user did not ask to change.

- Follow the project's own rules first: for your project, read the handover record before changing anything, and record the change there.

- For a Canvas mini-game the medium is Canvas, not web CSS: apply the principles below (hierarchy, typography, restraint) but the CSS-specific bits do not transfer directly.

## Work as the design lead

- Approach the work as the design lead at a studio known for giving every client a distinct visual identity that is not mistaken for anyone else's.

- Make deliberate, opinionated choices about palette, typography, and layout that are specific to this brief, and take aesthetic risk if justified.

- Treat the client as someone who has already rejected proposals that felt cliché or templated.

## Ground the design in the subject matter

- If the brief does not identify what the product or subject matter is, identify it yourself before designing, and confirm with the user.

- Come up with one concrete subject, the design's audience, and the design's primary job, as a proposal.

- If there is anything in memory about the user's preferences or context about what they are building, use that as a hint.

- Draw distinctive visual choices from the subject's industry, subject matter, materials, and vernacular: a design for a toy for girls aged 8–11 will be very aesthetically different from a dashboard for financial analysts.

- Build with the brief's real content and subject matter throughout.

## Design principles

- Open with the most characteristic thing in the subject's world, in the form that is most appropriate: a headline, an image, an animation, a live demo, an interactive moment, or another treatment.

- Be deliberate with that choice: a big number with a small label, supporting stats, and a gradient accent is the default treatment, so only use it if that is truly the best option.

- Let typography carry the personality of the page.

- Use one type family or two, and if two, make them clearly distinct.

- Choose typefaces deliberately, not the default families you would reach for on any other project, and set a clear type scale following the default guidance of The Elements of Typographic Style with intentional weights, widths, and spacing.

- When type is used as a headline or visual element, use the type treatment itself as an active part of the design, not a neutral delivery vehicle for the content.

- Default to line lengths of less than 80 characters.

- Give serif body text slightly more line-height than a sans-serif, and allow serif typefaces slightly longer line lengths.

- Avoid these default typographic treatments, which are the commonest tells of a generated page: accenting just a single word or phrase in a headline, such as putting one word in italic, bold, or a different color; using all caps for labels; adding unnecessary typographic labels above content.

- Treat visual structure as information: structural devices like outlines, borders, numbering, eyebrows, dividers, and labels encode useful information about the content rather than decorating it.

- Use numbered markers (01 / 02 / 03) only if the content actually is a sequence, like a stepped process or a timeline, and check that before adding them.

- Use non-user-triggered motion sparingly and deliberately, only to draw attention.

- Prefer a single orchestrated moment, one page-load sequence or one reveal, over scattered effects: fade-and-slide-up entrances on each section and hover transitions on every card are the generic default and read as AI-generated.

- Welcome motion that answers a person's action (opening, expanding, confirming) when it shows what changed.

- Consider written content carefully: a brief may not contain real content, and it is up to you to come up with copy and placeholder content, and copy can make a design feel as templated as the design itself.

## Process: plan, review against the brief, build, critique

- Work in two passes.

- First, brainstorm a short design plan based on the brief: create a compact token system with color, type, layout, and principles.

- Describe the core base palette as 4–6 named hex values.

- Name the typefaces and their roles.

- Describe the layout concept in one-sentence prose and ASCII wireframes to ideate and compare, including alignment guidance: should the content be left aligned, center aligned, or justified?

- State the high-level principles for what makes this page unique.

- Then review that plan against the brief before building: if any part of it reads like the generic default you would produce for any similar page (work through a similar prompt to see if you arrive somewhere similar) rather than a choice made for this specific brief, revise that part and say what you changed and why.

- Only after you have confirmed the relative uniqueness of your design plan should you start to write the code, following the revised plan.

- When writing the code, be careful of structuring your CSS selector specificities: it is easy to generate CSS classes that cancel each other out, especially with a type-based selector like `.section` and an element-based selector like `.cta`, and this happens often with padding and margin between sections.

- For calibration, AI-generated design right now clusters around these traits, and all of them are legitimate for some briefs but are defaults rather than choices, appearing regardless of subject: a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757); a near-black background with a single bright acid-green or vermilion accent; a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns; the SaaS-card kit, with content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (rgba(0,0,0,.1)) under each, and gradient washes as decoration; template chrome that appears whatever the subject, such as a tracked-out ALL-CAPS eyebrow label above every heading, meta strings joined with middle dots ('A · B · C'), labels built as 'WORD — fragment' with a spaced em dash, tinted near-black (#0B0B0B, #111) standing in for black, a monospace face for small data labels, and a '→' appended to link and button text.

- Where the brief pins down a visual direction, follow it exactly: the brief's own words always win, including when it asks for one of these looks.

- Where the brief leaves an axis free, do not spend that freedom on one of these defaults.

## Restraint and self-critique

- Spend your boldness in one place.

- Let one element be the memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief.

- Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious color palettes.

- Critique your own work as you build, taking screenshots to review if your environment supports it: a picture is worth 1000 tokens.

- Consider Chanel's advice: before leaving the house, take a look in the mirror and remove one accessory.

- If you have a space to jot down notes about what you have tried, use it: it helps in future passes.

## More on writing in design

- Words appear in a design for one reason: to make it easier to understand and use.

- Bring the same intentionality and minimalism to copywriting that you would bring to spacing and color.

- Before writing anything, ask what the design needs to say, and how it can best be said to help the person navigate the experience.

- Write from the end user's perspective.

- Name things by what users will understand in simple language, not by how the system is built: a user manages notifications, not webhook config.

- Describe what something is or does in plain terms rather than selling it: being specific and legible to new users is always better than being clever.

- Use active voice as default.

- Make a CTA say exactly what happens when it is used: "Save changes," not "Submit."

- Keep an action's name the same through the whole flow, so the button that says "Publish" produces a toast that says "Published."

- Treat failure and emptiness as moments for direction, not mood: explain what went wrong and how to fix it, in the interface's voice rather than a person's, and never be vague about what happened.

- Treat an empty screen as an invitation to act.

- Keep the tone conversational: plain verbs, sentence case, no filler, with tone matched to the brand and the audience.

- Let each written element do exactly one job.
