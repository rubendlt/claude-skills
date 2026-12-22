---
name: apple-design
description: Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet interactions, momentum and interruptible transitions, translucent materials and depth, typography (optical sizing, tracking, leading), reduced-motion, the design foundations (feedback, spatial consistency, restraint), navigation and modals, discoverability, search, UX writing (PACE, alerts, voice and tone, naming), charts, inclusive design, Liquid Glass rules, hybrid touch and pointer input, tips, privacy, accessible custom controls, phased redesigns and installed web apps.
---

# Apple Design

## Contents

- Initial Response
- The Core Idea
- 1. Response — kill latency
- 2. Direct manipulation — 1:1 tracking
- 3. Interruptibility — the single most important principle
- 4. Behavior over animation — use springs
- 5. Velocity handoff — the seam between drag and animation
- 6. Momentum projection — animate to where the gesture is *going*
- 7. Spatial consistency — symmetric paths, anchored origins
- 8. Hint in the direction of the gesture
- 9. Rubber-banding — soft boundaries
- 10. Gesture design details (the "feel" checklist)
- 11. Frame-level smoothness
- 12. Materials & depth — translucency conveys hierarchy
- 13. Multimodal feedback — motion + sound + haptics
- 14. Reduced motion & accessibility
- 15. Typography — optical sizing, tracking, leading
- 16. Design foundations — the eight principles
- 17. Process
- 18. Structure, navigation and modals (*Design foundations from idea to interface*, WWDC25; *Explore navigation design for iOS*, WWDC22)
- 19. Discoverability (*Discoverable design*, WWDC21)
- 20. Search (*Design intuitive search experiences*, WWDC26)
- 21. Writing for interfaces (*Writing for interfaces*, WWDC22; *Add personality to your app through UX writing*, WWDC24; *Make a big impact with small writing changes*, WWDC25)
- 22. Charts (*Design app experiences with charts* and *Design an effective chart*, WWDC22)
- 23. Inclusion and transitions (*Principles of inclusive app design*, WWDC25; *Enhance your UI animations and transitions*, WWDC24)
- 24. Naming features and labels (*Craft clear names for features and labels in your app*, WWDC26)
- 25. Liquid Glass and the 2025 design system, rules that carry over (*Meet Liquid Glass*, *Get to know the new design system*, WWDC25; extends § 12)
- 26. Hybrid input: touch on a pointer-first interface (*Design for Touch on Mac*, 2026)
- 27. Tips, privacy and accessible custom controls (*Make features discoverable with TipKit*, WWDC23; *Integrate privacy into your development process*, WWDC25; *Refine accessibility for custom controls*, WWDC26)
- 28. Shipping a redesign without a rewrite (*Liquid Glass Showcase: Slack*, *AllTrails: Momentum without a rewrite*, *Design with SwiftUI*, Meet with Apple 2025–26)
- 29. Web apps on the home screen and Dock (*What's new in web apps*, WWDC23)
- 30. More principles (*Essential Design Principles*, WWDC17; *Intentional Design*, WWDC18) — extends § 16
- 31. Process: define, explore, critique, prototype, present (*Prototyping: Fake It Till You Make It*, WWDC14; *Iterative UI Design*, WWDC16; *60-Second Prototyping* and *Communication Between Designers and Engineers*, WWDC17; *Presenting Design Work*, WWDC18; *Design with SwiftUI*, WWDC23)
- 32. Feedback across a button's life, and sound (*The Life of a Button*, WWDC18)
- 33. Alerts, menus and pickers (*Writing Great Alerts*, WWDC17; *Design with iOS pickers, menus and actions*, WWDC20)
- 34. First launch, permissions and notifications (*Love at First Launch*, WWDC17; *Designing Notifications*, WWDC18)
- 35. Subscriptions (*Designing for Subscription Success*, tech talk)
- 36. Brand identity inside platform conventions (*Communicate your brand identity on iOS*, WWDC26)
- 37. Choosing a typeface (*How to Pick a Custom Font*, WWDC17)
- 38. A global audience (*Designing for a Global Audience*, WWDC17)
- 39. Visual accessibility (*Visual Design and Accessibility*, WWDC19; *Make your app visually accessible*, WWDC20)
- 40. Designing AI and ML features (*Designing Great ML Experiences*, WWDC19; *Design for intelligence*, WWDC20)
- 41. Pointer and hover (*Design for the iPadOS pointer*, WWDC20; *Elevate the design of your iPad app*, WWDC25) — applies to hover on the web
- 42. Web details from Safari (*Design for Safari 15*, WWDC21; *Designing for iPhone X*, tech talk) — complements `mobile-native`
- 43. Large screens and desktop-like apps (*Designed for iPad*, WWDC20; *Elevate your tab and sidebar experience*, WWDC24; *Elevate the design of your iPad app*, WWDC25; *Size Classes and Core Components*, WWDC17) — useful for panels and web apps
- 44. App icons and glyphs (*App Icon Design* and *Designing Glyphs*, WWDC17)
- 45. Dark mode and a semantic color system (*What's New in iOS Design*, WWDC19)
- 46. Sound for notifications and UI (*Designing Sound*, WWDC17) — extends § 13 and § 32
- 47. Inclusive design in practice (*The practice of inclusive design* and *The process of inclusive design*, WWDC21) — extends § 23
- 48. Location privacy (*Design for location privacy*, WWDC20) — extends § 27
- 49. Prototyping with coding agents (*Create UI prototypes using agents in Xcode*, WWDC26) — extends § 31
- 50. Comfort in motion (*Design considerations for vision and motion*, WWDC23) — extends § 14
- Quick Reference
- Sources

## Initial Response

If the user runs this skill on its own, with no request attached, reply only with:

> I'm ready to help you build fluid, Apple-style interfaces on the web, my knowledge comes from Apple's WWDC design talks, translated for the web.

Otherwise, start on the request.

How Apple builds interfaces that stop feeling like a computer and start feeling like an extension of you. This knowledge comes from Apple's WWDC design talks — chiefly *Designing Fluid Interfaces* (WWDC 2018) — distilled and translated into the web platform (CSS, Pointer Events, `requestAnimationFrame`, spring libraries like Motion/Framer Motion).

The through-line: **an interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant.** Springs are the tool that makes all of this natural, because they are inherently interruptible and velocity-aware.

## The Core Idea

> "When we align the interface to the way we think and move, something magical happens — it stops feeling like a computer and starts feeling like a seamless extension of us."

An interface is fluid when it behaves like the physical world: things respond instantly, move continuously, carry momentum, resist at boundaries, and can be redirected mid-motion. Everything below is a way to get closer to that.

Apple frames design as serving four human needs: **safety/predictability, understanding, achievement, and joy.** Every rule here serves one of them.

## 1. Response — kill latency

The moment lag appears, the feeling of directness "falls off a cliff." Response is the foundation everything else is built on.

- **Respond on pointer-down, not on release.** Highlight a button the instant it's pressed. Waiting for `click`/touch-up to show feedback feels dead.
- **Be vigilant about every latency.** Audit debounces, artificial timers, transition waits, and the ~300ms tap delay. Anything on the input path that isn't essential is a regression.
- **Feedback must be continuous *during* the interaction, not just at the end.** For a drag, slider, or drawer, update the UI 1:1 with the pointer the whole way through — never animate only when the gesture completes.

```css
/* Feedback lives on the press, and it's instant */
.button:active {
  transform: scale(0.97);
  transition: transform 100ms ease-out;
}
```

## 2. Direct manipulation — 1:1 tracking

> "Touch and content should move together."

When the user drags something, it must stay glued to the finger — and respect the offset from *where they grabbed it*. Snapping to the element's center on grab breaks the illusion immediately.

- Use Pointer Events with `setPointerCapture` so tracking continues even when the pointer leaves the element's bounds.
- Track a short **velocity/position history** (last few `pointermove` events), not just the current point — you'll need velocity at release.
- **Respond from the first pixel.** A pinchable card scales with the fingers from the start and only animates once the threshold is crossed; a 0→1 jump at the threshold gives no hint that the gesture exists (Rauno Freiberg, `fuentes/equipos/guia.md` § 11).
- **Commit on release for destructive actions,** even after the threshold, so the user can change their mind mid-gesture; light actions can fire during the gesture (Rauno Freiberg).

```js
el.addEventListener('pointerdown', (e) => {
  el.setPointerCapture(e.pointerId);
  const grabOffset = e.clientY - el.getBoundingClientRect().top; // respect where they grabbed
  // ...track position + timestamp history for velocity
});
```

## 3. Interruptibility — the single most important principle

> "The thought and the gesture happen in parallel."

Every animation must be interruptible and redirectable at any moment. A user must be able to grab a moving element mid-flight and reverse it without waiting for the animation to finish. A closing modal the user grabs again should follow the finger — not finish closing first, then reopen.

- **Never lock out input during a transition.**
- **Always animate from the *presentation* (current) value, never the target value.** On interrupt, read the element's live on-screen transform and start the new animation from there. Starting from the logical/target value causes a visible jump.
- **Avoid CSS transitions and `@keyframes` for anything gesture-driven** — they can't be smoothly grabbed and reversed mid-flight. Springs animate from the current value by default, which is exactly what interruption needs.
- **When a gesture reverses, blend velocity — don't hard-cut it.** Replacing one animation with another at a reversal creates a velocity discontinuity, a "brick wall." Spring libraries that carry velocity through a re-target avoid it. (This is what iOS's *additive animations* do natively; on the web, choose a spring library that re-targets from the current velocity.)
- **Decompose 2D motion into independent X and Y springs.** A single spring on a 2D distance desyncs when X and Y have different velocities.

## 4. Behavior over animation — use springs

> "Think of animation as a conversation between you and the object, not something prescribed by the interface."

A pre-scripted, fixed-duration animation can't respond to new input. A spring can — new input just changes the target, and the motion stays continuous. Reach for springs for anything a user can touch.

Apple deliberately replaced the physics triplet (mass/stiffness/damping) with two designer-friendly parameters. Think in these:

- **Damping ratio** — controls overshoot. `1.0` = critically damped, no bounce, smooth settle. `< 1.0` = overshoots and oscillates. Lower = bouncier.
- **Response** — how quickly the value reaches the target, in seconds. Lower = snappier. **This is not "duration"** — a spring has no fixed duration; its settle time emerges from the parameters.

**Defaults:**
- Start most UI at **damping `1.0`** (critically damped) — graceful and non-distracting.
- Add bounce (**damping ~`0.8`**) **only when the gesture itself carried momentum** (a flick, a throw, a drag release). Overshoot on a menu that just faded in feels wrong; overshoot on a card you flicked feels right.

**Concrete values Apple ships:**

| Interaction | Damping | Response |
| --- | --- | --- |
| Move / reposition (e.g. PiP) | `1.0` | `0.4` |
| Rotation | `0.8` | `0.4` |
| Drawer / sheet | `0.8` | `0.3` |

**Web mapping (Motion / Framer Motion):** the `bounce` + `duration` spring API maps closely to Apple's damping + response. A safe house style is `bounce: 0` springs everywhere by default (Motion's `damping` is a physics coefficient, not Apple's damping ratio); reserve bounce for momentum-driven, physical interactions.

```js
import { animate } from 'motion';

// Critically damped default (no overshoot)
animate(el, { y: 0 }, { type: 'spring', bounce: 0, duration: 0.4 });

// Momentum interaction — a little bounce, only because a flick preceded it
animate(el, { y: target }, { type: 'spring', bounce: 0.2, duration: 0.4 });
```

## 5. Velocity handoff — the seam between drag and animation

When a gesture ends, the animation must **continue at the finger's exact velocity**, so there's no visible seam between dragging and animating. This is the detail that most separates "fluid" from "fine."

Pass the pointer's release velocity as the spring's initial velocity. Some spring APIs want **relative** velocity — normalize it by the remaining distance to the target:

```
relativeVelocity = gestureVelocity / (targetValue − currentValue)
```

Example: element at `y=50`, target `y=150` (100px to go), finger moving 50px/s → initial spring velocity = `50 / 100 = 0.5`. Framer Motion / Motion take absolute px/s velocity directly (`velocity` option), so you usually hand it the raw value.

## 6. Momentum projection — animate to where the gesture is *going*

> "Take a small input and make a big output."

Don't snap to the nearest boundary from the *release point*. Use velocity to **project the resting position** — exactly like scroll deceleration — then snap to the target nearest that projected point. This is what makes a flick feel like it throws the element.

Apple's exact projection function (from the *Designing Fluid Interfaces* sample code):

```js
// decelerationRate ≈ 0.998 for normal scroll feel; 0.99 for snappier
function project(initialVelocity /* px/s */, decelerationRate = 0.998) {
  return (initialVelocity / 1000) * decelerationRate / (1 - decelerationRate);
}

const projectedEndpoint = currentPosition + project(releaseVelocity);
const target = nearestSnapPoint(projectedEndpoint);   // choose target from the projection
animateSpringTo(target, { velocity: releaseVelocity }); // then hand off velocity (§5)
```

Note: the physics-textbook `v²/(2·decel)` is *not* what Apple ships — use the exponential-decay form above. This is the standard behavior in good bottom-sheets and carousels (Vaul, Embla).

## 7. Spatial consistency — symmetric paths, anchored origins

> "If something disappears one way, we expect it to emerge from where it came."

- **Enter and exit along the same path.** A panel that slides in from the right must dismiss to the right. In-from-right / out-the-bottom feels disconnected and confusing.
- **Anchor interactions to their source.** A menu, popover, or sheet should originate from the element that triggered it — set `transform-origin` to the trigger, so the spatial relationship between button and content is obvious. (This is the same origin-awareness point as popovers scaling from their trigger, not their center.)
- **The origin says where it comes from:** Spotify opens from its icon when it's visible and otherwise slides in from the right, its place in the app switcher; the clock always grows from the island because there is only one (Rauno Freiberg, `fuentes/equipos/guia.md` § 11).

## 8. Hint in the direction of the gesture

Humans predict a final state from a trajectory. Intermediate motion should telegraph where things are going — Control Center modules "grow up and out toward your finger." Make the in-between frames point at the outcome, not just interpolate blindly to it.

## 9. Rubber-banding — soft boundaries

At an edge, resist progressively instead of stopping hard. A hard stop reads as "frozen"; continuous resistance reads as "responsive, but there's nothing more here." Apply damping that increases the further past the boundary the user drags.

```js
// The further past the bound, the less the element follows — real things slow before they stop
function rubberband(overshoot, dimension, constant = 0.55) {
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```

## 10. Gesture design details (the "feel" checklist)

- **Tap:** highlight on touch-*down* (instant), commit on touch-*up*. Add ~10px of hysteresis/hit padding around the target, and allow cancel-by-dragging-away and back.
- **Drag/swipe:** require a small movement threshold (hysteresis, ~10px) before committing to a direction, then track 1:1.
- **Detect all plausible gestures in parallel from the first move**, then confidently cancel the losers once intent is clear. Avoid recognizers that only report a *final* state (`swipeleft`-type events) — they throw away the continuous tracking you need for feedback.
- **Minimize disambiguation delays.** Double-tap detection unavoidably delays single taps; only pay that cost where double-tap truly exists.

## 11. Frame-level smoothness

Smoothness is about *what's in the frames*, not just the frame rate.

- For very fast motion, a subtle **motion blur / stretch** encodes speed and reads better than a hard sharp streak.
- `requestAnimationFrame` is the web's display-synced clock (Apple uses `CADisplayLink`). Animate only compositor-friendly properties — `transform` and `opacity` — and add `will-change` only after you measure a shift or dropped frames (see `../animation-performance/SKILL.md`).

## 12. Materials & depth — translucency conveys hierarchy

Apple uses translucent materials as a floating functional layer that brings structure without stealing focus. On the web, approximate with `backdrop-filter`.

- **Build nav/toolbars/sheets as translucent layers** (`backdrop-filter: blur()` + a semi-transparent background) with content scrolling underneath — not opaque bars that consume a fixed strip.
- **Material weight encodes hierarchy:** darker/heavier materials separate structural regions (sidebars); lighter materials draw attention to interactive elements (buttons). **Never stack a light translucent surface on another** — legibility collapses.
- **Bigger surfaces should read as thicker:** stronger blur + a deeper shadow than small chips. Consider context-aware shadow — heavier over busy/text content for separation, lighter over plain backgrounds.
- **Dim to focus, separate to keep flow.** A modal task pairs the surface with a dimming scrim and pushes the background back/down. A parallel, non-blocking panel uses translucency and offset *without* a scrim so the flow isn't broken. For stacked sheets, progressively dim and push back each parent layer.
- **Vibrancy keeps text legible over changing backgrounds.** Over blurred/translucent surfaces, don't use flat gray text — use higher-contrast, slightly heavier weight, and a small letter-spacing bump. Put color on a solid layer, not the translucent foreground.
- **Scroll edge effects, not hard dividers.** Instead of a 1px border under a sticky header, fade a small blur/gradient mask where content meets floating chrome — only where floating UI actually overlaps content.
- **Materialize, don't just fade.** For glass/blur surfaces, animate blur radius and scale together on enter/exit, so the surface reads as a real material arriving rather than a plain opacity fade.

```css
.toolbar {
  background: rgba(255, 255, 255, 0.6);
  backdrop-filter: blur(20px) saturate(180%);
  border-top: 1px solid rgba(255, 255, 255, 0.4); /* bright top edge = light catching the material */
}
```

## 13. Multimodal feedback — motion + sound + haptics

Three rules for combining senses (from *Designing Audio-Haptic Experiences*):

1. **Causality** — it must be obvious what caused the feedback. Trigger it on the actual causal event (the toggle flipping, the item snapping home), and match its character to the action's physicality.
2. **Harmony** — the visual, the sound, and the haptic must fire on the **same frame**. Latency between them destroys the illusion. Don't let a CSS transition lag the audio/haptic (Vibration API).
3. **Utility** — add feedback only where it earns its place. Reserve haptics/sound for meaningful moments (success, error, commit, snap). Over-feedback trains users to ignore all of it.

## 14. Reduced motion & accessibility

Reduced motion doesn't mean *no* feedback — it means a gentler, non-vestibular equivalent. Respond to three independent signals and bake them into your components:

- **`prefers-reduced-motion: reduce`** — replace slides/springs/parallax with short opacity **cross-fades or static transitions**. Drop elastic/overshoot. Keep opacity/color changes that aid comprehension.
- **`prefers-reduced-transparency: reduce`** — make translucent surfaces frostier/solid: raise background opacity, drop the blur.
- **`prefers-contrast: more`** — near-solid backgrounds with a defined, contrasting border.

Also: avoid full-viewport moving backgrounds, slow looping oscillations (near 0.2 Hz / one cycle per 5s), and abrupt brightness jumps (ease dark↔light theme changes). Make large moving objects semi-transparent while they travel, and fade big surfaces out during a large reposition and back in once settled.

```css
@media (prefers-reduced-motion: reduce) {
  .sheet { transition: opacity 200ms ease; transform: none !important; }
}
@media (prefers-reduced-transparency: reduce) {
  .toolbar { background: white; backdrop-filter: none; }
}
```

## 15. Typography — optical sizing, tracking, leading

Apple designs type to change shape with size; the same discipline applies on the web. (From *The Details of UI Typography*, WWDC 2020.)

- **Tracking (letter-spacing) is size-specific — never one value for all sizes.** Large display text wants *negative* tracking (letters read too far apart as they grow); small text wants slightly *positive* tracking for legibility. A fixed `letter-spacing` is wrong somewhere. Tighten headings, leave body near `0`.
- **Leading (line-height) tracks size inversely.** Tight on large headings, looser on body copy. Increase it for scripts with tall ascenders/descenders; tighten it for dense, information-heavy UI.
- **Build hierarchy from weight + size + leading as a set,** not size alone. Emphasize with weight — it adds presence without taking more space.
- **Respect the user's text-size setting** (Dynamic Type). Scale layout *with* the text — spacing in `rem`/`em`, not fixed px — so a larger font doesn't break the layout.
- **Default to the platform's system font** before a custom face; it already ships optical sizing, tracking tables, and legibility tuning. Override only with a reason.

```css
:root { font: 100%/1.5 system-ui, sans-serif; } /* body: system font, comfortable leading */

.display {
  font-size: clamp(2rem, 5vw, 4rem);
  line-height: 1.05;        /* tight leading for large text */
  letter-spacing: -0.02em;  /* negative tracking as it grows */
  font-optical-sizing: auto;
}
```

## 16. Design foundations — the eight principles

The motion and craft above serve Apple's eight design principles (*Principles of Great Design*, WWDC 2026). Use these as the names you reason with:

1. **Purpose.** Make with intention; decide what *not* to build. Every feature asks for the user's time, attention, and trust — spend that budget only where it pays off.
2. **Agency.** Keep people in control: offer choices, don't force a single path. Back it with forgiveness — easy undo for slips, a confirmation dialog only for genuinely destructive, irreversible actions (use sparingly; overusing it trains people to click through).
3. **Responsibility.** Act in the user's interest. Privacy: ask at the right moment, only for what's needed, transparently. Safety: anticipate misuse and harm — especially with AI (an allergy-aware recipe app must not suggest a harmful ingredient). Add previews, confirmations, disclaimers; cut a feature whose risk outweighs its value.
4. **Familiarity.** Build on what people already know. Use metaphors that are neither too literal nor too abstract (a trash can means delete), and honor their physics. Be consistent: things that look the same must behave the same and live in the same place (close is always top-left on macOS) so people can predict what happens next. Only break a familiar pattern if you can prove it's better — then test it, don't assume.
5. **Flexibility.** Design for different contexts, devices, and the full range of abilities. Adapt to the platform (iPhone = quick touch; desktop = deep workflows with precise pointer control) and to the situation. Design inclusively (age, language, expertise, accessibility). When no single layout fits everyone, let people personalize — rearrange controls, hide what they don't use.
6. **Simplicity — not minimalism.** Strip the unnecessary so the core purpose shines; burying everything in one place looks minimal but isn't simple. Be concise (plain language, no jargon, fewer steps) and clear (use hierarchy — order, spacing, contrast — so the most important thing is the most obvious). Every element earns its place; sometimes *adding* context simplifies (a video scrubber that shows time remaining). Show the common path first, advanced options one level deeper.
7. **Craft.** Uncompromising attention to detail builds trust. Beautiful typography, colors that adapt to light/dark, clear iconography, and responsive animations that give immediate, natural feedback. Nothing is random — every spacing, timing, and alignment value is a deliberate choice you can defend. Jittery scroll, misaligned icons, and layouts that break on rotation read as carelessness. Craft needs iteration and longevity — keep evolving the design as features and hardware change.
8. **Delight.** The result of getting the other seven right, not confetti tacked on top. Decide the emotion you want people to feel (calm, confident, excited) and reinforce it in every decision.

Tactical rules that serve these:

- **Feedback comes in four kinds:** status, completion, warning, error. Confirm meaningful actions, expose ongoing status, warn before problems, validate inline (not on submit).
- **Wayfinding.** Every screen should answer: Where am I? Where can I go? What's there? How do I get out? Never trap the user.
- **Grouping & mapping.** Proximity implies relationship; place a control near what it affects and arrange controls to mirror what they change. If you need a label to explain a control, the mapping is weak.
- **Direct, specific labels beat safe generic ones.** Name nav items for their contents ("Progress", "Library"), not vague umbrellas ("Home"). Specificity creates predictability.

## 17. Process

- **Prototype interactively — an interactive demo is worth "a million static designs."** You discover the interface by building and playing with it; a working prototype also sets a concrete bar that prevents a mediocre final implementation.
- **Design interaction and visuals together.** "You shouldn't be able to tell where one ends and the other begins." Motion is not a layer added after the pixels.
- **Test with real people in real context**, and review motion with fresh eyes — play it in slow motion / frame-by-frame to catch what's invisible at full speed.

---

**Sections 18–29 added on 06/12/2026** from WWDC talks read by transcript (sources at the end). Apple writes these talks for iOS, but what follows is the reasoning, which carries over to web and Expo. Exact measurements stay in `normas`.

## 18. Structure, navigation and modals (*Design foundations from idea to interface*, WWDC25; *Explore navigation design for iOS*, WWDC22)

- **Information architecture first:** write down everything the app does, imagine when and where someone uses it, then cut what isn't essential, rename what isn't clear and group what belongs together. If you can't say what is essential, the screen can't say it either.
- **The top of the screen says where you are.** A title with the screen's name, not a menu and not a branded wordmark that people skip. Screen-specific actions go in that top bar, not in the tab bar.
- **Tabs are for navigation, never for actions.** "Add" goes inside the section where people use it. Every extra tab is one more decision and makes the app look bigger than it is.
- **Tabs mirror the hierarchy and share the load.** The first tab tends to collect every feature; spread functionality so each tab stands on its own (a tab per real object: places, itineraries).
- **No "Home" tab that duplicates actions from other tabs** to fix discoverability: features end up fighting for space and people lose track of where things live. Repeating *content* in several places is fine; repeating *actions* confuses. **Never switch tabs automatically** when someone taps something inside a view.
- **The tab bar stays visible all the way down**, so people can compare across sections while each tab keeps its state.
- **Push vs modal.** Push (slide in from the trailing side) for drilling into detail, every time there's a chevron, and for anything people move in and out of often (chats). Modal (from the bottom, covering the tab bar) only for a self-contained task: a simple one (new reminder), a multi-step one (add a card), or full-screen content (a workout video).
- **Modal anatomy:** title; the preferred action on the right as an affirmative verb in bold, disabled until the required fields are filled; "Cancel" on the left, which asks for confirmation only if data was entered. An "X" only when there's no input (an article); with filters or fields, "X" leaves people wondering whether it applies or discards. Avoid modals on top of modals.
- **Back label = the previous screen's title**, so nobody has to remember how they got there. In right-to-left languages, push direction flips.
- **When a grid holds two items or long text, use a list:** it scans faster, takes less height and handles long names. Collections (grids) are for many images with consistent spacing and little text.
- **Group large content by time** (recent, continue watching, seasonal), **by progress** (drafts, half-finished), or **by relationship** (related items). It reduces choice overload and makes the app feel one step ahead.
- **Squint test** for hierarchy: what do the eyes land on first? Text over images gets a subtle gradient or blur behind it. Color for UI uses semantic names by purpose (label, secondary background) so it adapts to dark mode and contrast settings; the brand palette goes into illustrations and accents.

## 19. Discoverability (*Discoverable design*, WWDC21)

- **Test: before touching anything, people should know what they can do and how.** Tutorials don't fix this: people skip onboarding screens and wouldn't remember them anyway.
- **Rank features by importance and frequency.** The essential ones are visible right away (tab bar); preferences can sit one tap deeper (profile).
- **The hamburger menu hid features in testing:** closed, nobody knows what's inside. Minimal isn't simple; hiding things to look clean means features get forgotten. Too many tabs shrinks targets and adds complexity: it's a trade-off, decided by priority.
- **Words resolve ambiguous icons.** Even a camera can mean photo, scan or QR; the label "New" says what it does. If the pattern is familiar (back chevron), no extra cue is needed; if it's new, add words or on-screen elements.
- **Blank page problem:** an empty search box or canvas paralyses. Show example queries or input types (by ingredient, place, friend).
- **Teach in context, not up front:** a camera outline that changes when framing is right, the shutter disabled with the reason shown ("Looking for toast…"), haptic when it's the right moment.
- **Gestures are shortcuts, never the only way.** Keep a visible button for the same action. Standard gestures first; if you invent one, copy a real-world action (scratch out to delete). Watch for conflicts: double tap means "like" on social apps and "zoom" in Photos and Maps.
- **Transitions hint at gestures:** if the back button triggers a slide-down, people learn they can swipe down. Show the edges of neighbouring items to hint at horizontal swipe.
- **Organize by behavior, not by attribute.** Categories by ingredient don't scale and don't help decide; by how people actually discover things (restaurants nearby, shared by friends, personal picks) does. Visible section headers so people can skip a whole group.
- **Recommendations people can steer:** say why ("Because you added avocado toast"); put the edit control next to it, visible, not in a "More" menu; use labels with explicit consequences ("Suggest less avocado toast", "Stop suggesting"). A heart was read as "favorite" and a thumbs up as "public like"; only a label ("Suggest toast like this") made the effect on recommendations clear.

## 20. Search (*Design intuitive search experiences*, WWDC26)

- **Keep the core search elements** even with a custom brand: magnifying-glass icon, placeholder, clear button, a way out.
- **Where search goes depends on two questions:** how people navigate the app, and what the search covers. Placement sets the expected scope.
- **Global search in a tabbed app = a search tab.** Two variants: a landing page with categories and suggestions when people browse to explore (TV, music); a tab that opens the keyboard straight away when they know what they want (phone contacts).
- **Search scoped to one section sits inline under that section's title**, with a placeholder that names the scope ("Search your albums").
- **Desktop with columns:** search at the trailing end of the toolbar when it searches everything or filters the detail view; at the top of the sidebar when it filters only that list.
- **Recent searches on focus**, curated (sometimes only results the person actually opened), each removable plus "Clear all".
- **Predictive suggestions while typing:** complete what the person is writing, show the typed part and the completion differently, few of them so results stay front and center.
- **Start broad, then narrow:** a scope control (all / current folder) and filters that depend on what's being searched (restaurant filters ≠ trail filters). Tokens (filters as chips inside the field) are powerful but hard to discover: add them on top of visible filters, never instead of them.
- **No results:** a real empty state that repeats the search text, so typos are caught at a glance. A blank view looks like the search didn't run.

## 21. Writing for interfaces (*Writing for interfaces*, WWDC22; *Add personality to your app through UX writing*, WWDC24; *Make a big impact with small writing changes*, WWDC25)

**PACE — Purpose, Anticipation, Context, Empathy:**

- **Purpose:** each screen, and each whole flow, has one main thing to say. Headline and button carry it, because people don't read in order. Know what to leave out: the overheating screen went from a paragraph of causes to "Temperature" + one sentence + an "Emergency" button. Tell people why a feature exists.
- **Anticipation:** the conversation answers "what comes next?". The default option is the likely one ("Change next alarm only" before "all weekends").
- **Context:** what is the person doing? Walking: one big button ("Record outdoor walk"); after stopping, more data. Text goes where the eyes are (under the panorama arrow).
- **Empathy:** plain language with no idioms or jokes that won't translate; leave room for longer languages (Dutch wraps to two lines) and for scripts that need more height; abbreviations change by language (Catalan has no single-letter weekday). Accessibility labels describe intent, not just shape ("as if sharing a secret"), and use "person" instead of gender when it doesn't matter.

**Alerts and errors:**

- **Alert title names the object as a question,** buttons that make sense read alone: "Cancel Platinum Subscription?" → "Cancel Subscription" / "Keep Subscription". Never "Yes/No"; watch out for "Cancel" when the action itself is cancelling something.
- **Error:** says what went wrong and offers the button that fixes it ("Add Payment Method"), plus "Not Now". No error codes, no "Oops", no two buttons that do the same thing.
- **Empty states:** say what will appear and how ("Save episodes to listen later and they'll show up here"), not whimsy ("Nothing strike your fancy?").

**Four small edits (WWDC25):**

1. **Remove filler:** "simply", "quickly", "easily" assume the user's context (the parking app that was neither simple nor quick). Keep an adjective only if it explains how things work ("feed your pets *automatically*").
2. **No interjections or pleasantries in problems:** "Uh oh", "We're sorry", "10 short minutes!" sound like you're not taking it seriously. Exclamation marks only for real celebrations.
3. **No repetition:** merge headline and body that say the same thing. "We're running late / your driver won't make it on time / 10 minutes" → "Delivery delayed 10 minutes".
4. **Lead with the why:** "To get reservation updates, enter your phone number" instead of putting the benefit last.

Plus: a **word list** (term to use · terms not to use · definition), button names included, so the same action always has the same name. And **read it out loud**.

**Voice and tone (WWDC24):** voice is what doesn't change (Apple: clarity, simplicity, friendliness, helpfulness); find yours by describing the app as a person on sticky notes and grouping the adjectives into 2–3 traits. Tone is turning those qualities up or down per moment: health alert = clarity at maximum with the exact figures ("above 120 BPM… for 10 minutes starting 9:59 AM"); achievement = friendliness up ("Three cheers!"); no connection = helpfulness and clarity ("Turn on cellular data or use Wi-Fi"). None goes to zero, and personality never costs usefulness.

## 22. Charts (*Design app experiences with charts* and *Design an effective chart*, WWDC22)

- **Only the most important information becomes a chart:** a chart is a strong signal of "look here". Decide first which 2–3 insights the person needs (pattern, range, exact values) and design for those.
- **Test with real data early:** points looked great with smooth fake data and showed no pattern with real data; lines break visually when there are gaps (closed days). Bars handle zeros without drama.
- **Axes:** fixed range when there's a natural maximum (battery 0–100 %), dynamic when there isn't (steps); bars always start at 0. Around 4 grid lines in intuitive steps (multiples of 20, weeks of 7 days). Small preview charts carry no grid or labels: detail is one tap away.
- **The title states the takeaway, not the label:** "Total sales: 1,234 pancakes", or interpreted: "Up 12% this month, 1,234 pancakes". Read alone, it should be informative. Better than a small axis label off to the side.
- **Interaction:** the touch target is the whole column height, not just the bar. Everything you can do by touch must work by keyboard and screen reader; per-point labels put context first and use full words ("June 1, 36 pancakes").
- **Color adds, never carries alone:** shape or label underneath, color on top. Balance saturation and luminosity between categories, or one looks more important; pick colors distinct by name (purple and green, not purple and pink) and from the background. Meanings depend on culture (stocks: red is up in China).
- **From preview to detail, keep shape and numbers:** the expanded chart shows more of the same, never something different. Complexity is revealed progressively: static platter → interactive chart → deep exploration.
- **Familiar forms (bars, lines) for supporting charts;** a novel form only if it's central and gets introduced (Activity rings). **Differences signal change:** if two charts look alike, people assume they show the same thing; change color or bar style (horizontal) when data or metric changes.

## 23. Inclusion and transitions (*Principles of inclusive app design*, WWDC25; *Enhance your UI animations and transitions*, WWDC24)

- **Disability is the gap between what a body can do and what the design expects** (inclusion gap). Think in spectrums ("*some* vision") across vision, hearing, motor, speech and cognition, and work with disabled people rather than assuming.
- **Multiple senses:** every piece of information should be reachable another way (captions, audio, hands-free, import from photo or from text).
- **Customization as accessibility:** a dense view and a minimal view of the same data serve both experts and people who need less on screen.
- **Track inclusion debt:** write down the gaps you know about, like tech debt, so closing them gets planned.
- **Zoom from a large card into its detail** keeps the same element on screen and gives continuity; the transition stays grabbable the whole time, and an interrupted push turns into a pop instead of cancelling.

## 24. Naming features and labels (*Craft clear names for features and labels in your app*, WWDC26)

- **Three criteria, weighed per case:** it *belongs* (fits the app and the names around it), it *sets the right expectation* (people predict what they'll find, and it delivers), it *works everywhere* (languages, markets, platforms). Not every name passes all three; decide which matters most where the name lives.
- **Clarity beats brand where trust is at stake.** "Spending power" sounded good but was vague (credit limit? score?) and turned into a judgment when it was low; "current funds" sounded like a spreadsheet; "Balance" won because it's the standard word. Clever plan names ("Lightweight / Heavyweight") add a learning curve to a choice; if you keep them, you owe extra explanation.
- **Name what it does for the person, not the technology.** "Isolate vocals" is an audio-engineering term → "Enhanced Dialogue" says what is enhanced and for whom. An algorithm that groups photos is "Memories". A feature you *do* can take a verb.
- **Exercise:** with the audience in mind, sticky notes for what they should *think*, *feel* and *do*; group into themes (ease, excitement, security) and look for a name that carries them.
- **Say-it-out-loud test:** drop the name into a sentence you'd say to a friend ("just search in Visited Places"). If nobody would say it, it doesn't belong.
- **Names build on each other** and become the app's language: reuse the word already used across the interface ("places" throughout Maps). An invented word works when its parts explain it ("Auto Mix").

## 25. Liquid Glass and the 2025 design system, rules that carry over (*Meet Liquid Glass*, *Get to know the new design system*, WWDC25; extends § 12)

- **Glass only for the navigation layer floating over content**, never for the content itself (a list in glass competes and muddies hierarchy). Never glass on glass: what sits on top uses fills, transparency and vibrancy.
- **Tint only the primary action** (one per view); if everything is tinted nothing stands out. Brand color goes in the content layer.
- **The clear (more transparent) variant** only over rich media, with a dimming layer behind, and only when what sits on it is bold and bright. Otherwise the regular one.
- **At rest, content and floating controls don't overlap:** move or scale the content to keep them apart; overlap is only acceptable while scrolling.
- **Small surfaces flip light/dark with what's behind; large ones (menus, sidebars) don't**, because the flip would be distracting at that size.
- **Surfaces spring from their source:** the action sheet now opens from the tapped button, not from the bottom of the screen; a menu "pops open" where you tapped.
- **Hierarchy through layout and grouping, not decoration:** remove extra backgrounds and borders added to bars. Group bar items by function and frequency; never group a text button with an icon (it reads as one button); a crowded bar is the cue to move secondary actions into a "More" menu.
- **Persistent bar accessories hold persistent things only** (media player); a checkout button belongs with the content it serves.
- **Shapes:** three types: fixed radius, capsule (radius = half the height), and concentric (parent radius − padding). Capsules suit touch layouts; dense desktop UI keeps rounded rectangles for small controls and uses capsules only for standout actions. Corners that feel "pinched or flared" are usually a missing concentric radius; a component used both nested and alone gets a concentric radius with a fallback value. Near the screen edge on phones: capsule with extra margin.
- **Icons:** when the meaning isn't obvious (a pencil could mean annotate or edit, a check could mean select or confirm), use a text label. In menus, one icon introduces a group of related actions; don't repeat or tweak it on every row.
- **One anatomy across sizes:** design the structure once and let it scale (phone → tablet → desktop); grouped content stays together as the layout adapts, and components keep the same core behavior (selection, state) whatever their form.

## 26. Hybrid input: touch on a pointer-first interface (*Design for Touch on Mac*, 2026)

Applies to any web app used with both mouse and touch (laptops with touchscreens, tablets with keyboards).

- **Don't redesign for the secondary input.** Mac with touch looks identical to Mac without it; touch targets grow invisibly (36 pt on macOS, the same physical size as 44 pt on iOS), not the controls. On the web: enlarge the hit area with padding or a pseudo-element, not the visible control.
- **Hover actions with touch:** purely informational ones (tooltips) can stay hover-only; actions that touch already does (horizontal scroll) hide their hover buttons during touch; every other hover action must also exist elsewhere, usually in the item's context menu (long press). Only the most important hover actions appear on touch.
- **Small controls expand on touch:** a stepper, dial or short slider opens a larger version on tap without changing the value; tap-and-hold puts the knob under the finger.
- **Menus opened by touch get slightly taller rows** than the same menu opened by pointer.
- **Where on screen:** the edges (where the hand rests on the bezel) suit precise, dense controls (sidebars, inspectors); the center suits coarse gestures (pan, pinch). Tap selects, double tap opens, consistently across inputs. Every custom gesture also works with trackpad/mouse and has an equivalent in a menu.

## 27. Tips, privacy and accessible custom controls (*Make features discoverable with TipKit*, WWDC23; *Integrate privacy into your development process*, WWDC25; *Refine accessibility for custom controls*, WWDC26)

- **Tips (when a contextual hint is justified):** title = action phrase saying what the feature is; message = the benefit or how to do it, short enough to remember. Never for promotion, errors, improvements that need no action, or anything too long to remember. Target who would benefit: show it only after the person has used the related area a few times recently (e.g. opened the detail view 3 times in 5 days) and hasn't used the feature yet; next to the element it explains; one tip at a time with a cadence (e.g. one a day); dismiss it for good when the person performs the action or after a maximum number of showings; don't repeat it on another device.
- **Privacy as a design rule:** strong defaults (store the least, e.g. location not kept by default); set expectations before collecting; make changes of state visible in the moment (an indicator when the mic is on); every choice changes something real or explains its impact, and appears when it matters, not at first launch. **Prefer pickers to permissions:** a system photo picker gives only the chosen photos with no permission prompt (on the web: `<input type="file" accept="image/*">` needs none); a one-tap location button signals intent. With AI: say when AI is used and make training on user data opt-in. Write the app's "privacy assurances" as plain promises and test that they hold.
- **Accessible custom controls — four things from the visual form:** purpose (label), value, available actions, feedback while using it. A custom slider announces "Coffee, 6 oz, adjustable" and changes in steps with the standard gesture (on the web: `role="slider"`, `aria-valuenow`/`aria-valuetext`, arrow keys). Throttle live announcements (Apple: only when the value changed and ≥ 0.3 s passed). For 2-D pads or gestures, expose named actions ("Move up", "Move left"), and never make a gesture the only way.

## 28. Shipping a redesign without a rewrite (*Liquid Glass Showcase: Slack*, *AllTrails: Momentum without a rewrite*, *Design with SwiftUI*, Meet with Apple 2025–26)

- **Slack's order:** day one, only the elements used every day (home, conversation header, composer, tab bar, create menu); a month later the risky changes that rewire muscle memory (search moved to the tab bar, new header); then keep polishing flow by flow and adjust the roadmap from user reactions.
- **Brand lives in voice, theming and content, not in custom chrome.** Going native didn't cost Slack its identity; custom sidebar and navigation controls built years earlier slowed the iPad redesign, while native controls "swim with the OS" and come with new capabilities (landscape) for free. Several header versions were built and tried on device before choosing.
- **Search one tap away from every screen** (in the tab bar) instead of going back home to search.
- **AllTrails:** don't rewrite a large stable app; let the new approach grow in isolated, well-bounded surfaces (new flows, experiments, the design system) behind a solid bridge with the old code. Measure momentum (smaller PRs, faster reviews, fewer regressions), not percentage migrated.
- **From *Design with SwiftUI*:** at most one prominent (filled, accent) action per screen; keep tab and tool bars native and put personality elsewhere; lists for text (inset grouped style when categories need separating), with inline controls (toggle, stepper, selection) instead of extra screens for one action; collections for images, with curated, consistent images and titles of similar length; the accent color only where it means something (selected, completed), never as decoration; any non-system color tested for contrast and given an increased-contrast value; don't offer two ways to do the same thing.

## 29. Web apps on the home screen and Dock (*What's new in web apps*, WWDC23)

- **`display: "standalone"` in the manifest** is what turns an added site into an app on iOS (otherwise it opens in the browser) and is required for Web Push and badges on iOS; on Mac it removes the toolbar (only if the site has its own navigation).
- **`scope` and `start_url`:** links inside the scope stay in the app; outside, they open in the browser (on iOS, in an in-app Safari view). `id` distinguishes several web apps on one domain (shop vs forums) so notification and Focus settings sync per app.
- **Login:** keep auth state in cookies; Safari copies cookies, not localStorage, when the app is added, so localStorage-only auth logs people out. Magic links from email open in the default browser, not the installed app: offer a one-time code too. Force OAuth to stay in the app with `window.open`. Passkeys are the smoother option.
- **Ask for notification permission only after a user activation** (User Activation API); granting notifications also grants badging. Sound defaults: on for iOS, off for macOS; set `silent` explicitly if it matters.

---

**Sections 30–50 added on 06/12/2026** from talks read by transcript on developer.apple.com (WWDC 2014–2026 and tech talks; sources at the end). Only what wasn't already in §§ 1–29 or in the skills.

## 30. More principles (*Essential Design Principles*, WWDC17; *Intentional Design*, WWDC18) — extends § 16

- **Every action gets confirmation feedback**, discreet but hard to miss (sound, short animation). Better than an error: infer what the person meant and do something reasonable (Things 3 turns "June 31" into July 1). Validate inline.
- **The explain-it test:** let someone new use the app, explain out loud how it works, then compare what you said with what the screen says. Whatever you had to explain is what the design is missing.
- **Visibility vs clutter:** surface key status at higher levels (unread badges in the list); removing it "looks cleaner" but forces opening every item. Weigh it against density.
- **Consistency with the user's platform beats consistency with your brand or website:** use the share icon people know on that platform, not your web one. Internal consistency (few faces, sizes, colors; one icon style) reads as integrity.
- **Mental models:** changing how something familiar works in a product with users needs proof that it's objectively better, and is worst when it looks the same but behaves differently (the "Morty faucet": one lever for temperature, one for flow, looking like a normal tap). Labels and subtle form changes don't fix a broken mental model.
- **Mapping:** the control mirrors the movement (horizontal slider for a horizontal property, dial for rotation); controls ordered like the things they control; direct manipulation is the best mapping. Needing a label is the sign the mapping is weak.
- **Affordance by motion:** content that shifts slightly on tap hints that it scrolls.
- **Progressive disclosure, 80/20:** the print dialog shows printer, copies and pages; the rest is one click away. It can also bury things people would have wanted. Too much of any principle hurts: too much feedback annoys, too much visibility distracts, too much disclosure slows work.
- **Symmetry:** reflective for balance, translational (repetition of like elements) for order.
- **Intentional design (WWDC18):** *radical simplification* from context (a translator that is one big button; a singing app with its only control in a corner so you can hold the phone like a mic); *deep understanding* — the surface need (get fit) hides the real one (inertia), so Streaks Workout removes decisions: pick exercises once, order and reps are random; *extreme focus* — the rolling suitcase came from a pilot designing for 0.1 % of travellers and ended up serving everyone; *personal* — Carrot Weather writes as if talking to the developer's family, with a slider to tone it down, and it only works because the weather app underneath is good; *direct communication* — "Home" as a tab label avoids a decision, while direct labels limit and order what each tab may hold. Familiar patterns applied on autopilot are the enemy: ask why it has to be this way. Extend a metaphor only when it adds utility or delight.

## 31. Process: define, explore, critique, prototype, present (*Prototyping: Fake It Till You Make It*, WWDC14; *Iterative UI Design*, WWDC16; *60-Second Prototyping* and *Communication Between Designers and Engineers*, WWDC17; *Presenting Design Work*, WWDC18; *Design with SwiftUI*, WWDC23)

- **Define the app:** list every feature without judging → who it's for (you aren't the user, and "everyone" isn't an audience: write a few questions about their traits and pick the answers you serve) → customer goals + app goals (how it should feel; business goals like profit don't guide design) → keep only the features that serve both, park the rest.
- **Start with what you know** (the conversation screen, the menu). Draw over screenshots of real apps to borrow measurements, colors and type; believable content (real photos and copy, even three repeated photos); placeholder icons are fine (a typed "+"). After each element, zoom out to the device's real size to check it reads and can be tapped.
- **The first idea is almost never the right one.** Ask "what could we do differently?": row height, more or less information, white space, type, no photos, a 180° (text-led ↔ image-led), image proportions, cards, edge to edge, text over photo, mixed sizes, combinations, push to an extreme, another navigation (swipe). Start with many hand sketches and pick ~4 directions that are genuinely different, not variations.
- **Critique as a third party:** does it serve the user's and the app's goals? Enough information to act? Readable (low vision, color blindness)? Familiar controls and words? Does it feel the way we want? Eliminate in rounds. Watch for layouts that make one item look more important than it is (mixed "bento" sizes in a menu).
- **Flows:** buying straight from the detail screen felt abrupt (money spent with no summary); a classic cart added too many steps; buy buttons in the list plus a bottom tray with summary and confirmation kept every function, made it optional and felt shorter.
- **Prototype loop: make fake apps, show people, learn; repeat.** Before each one: what needs to be more real? what can be faked (everything else, as an image)? where will it be used? When showing: "do you know how to do X? is it easy? how would you improve it?" — to the people it's for, without explaining first, without arguing or defending. Afterwards: what works, what doesn't, what new ideas came up. The goal is to know what you don't know and choose what to explore next.
- **Test in context:** a timer prototype for a pH test vs a Rubik's cube surfaced a small start button, a countdown and exact time. Sun glare made Maps raise contrast; a flat route made the elevation chart look like a mountain until the Y axis was fixed. Designing for ideal data (nice photos, short labels) misleads.
- **Animation communicates the relationship between screens:** sliding up = temporary sheet; sideways = hierarchy; flip = settings behind; a hard cut = unrelated. Shared elements that travel between screens say "same information, other view"; stagger list items so they read as separate pieces; test both directions; exaggerate first, then pare down.
- **Small parametric tools** to sweep variants (line width, opacity, blend mode over varied backgrounds) beat static mockups. Prototyping on device surfaces the details static tools hide (image loading, pressed state, interaction thresholds).
- **Designers and engineers:** agree on component names (Alert, not popup/popover/modal; Navigation bar; Toolbar; Switch, not toggle); one source of truth for deliverables; start from standard components (accessibility for free) and ask if a custom one is worth it; show more than tell — a video or prototype plus the exact animation parameters; short reviews while the work is still open.
- **Presenting design work:** state objectives, the audience's objectives and the questions you need answered up front; agenda; recap the last meeting and show how their feedback changed the design. "No failure, only feedback": find the valid problem behind an unworkable suggestion; don't pretend to understand. Explain the process and the why, never "because I like it"; each problem in one sentence agreed with the audience, with evidence. Speak in first person ("here I am at my desk…") rather than flow diagrams, and demo — "no slide deck compares with one spectacular demo". Dialogue, not monologue. Story with beginning, middle and end contrasting today with a better future (Nancy Duarte). Keep it simple; never show working files or wing it.

## 32. Feedback across a button's life, and sound (*The Life of a Button*, WWDC18)

- **Three phases:** *before* (perceived affordance: label, shape, position next to what it affects), *during* (feedforward: highlight instantly on touch, not a slow fade; hit area larger than the visible shape; dragging off cancels and dragging back re-arms), *after* (feedback on the button and on the result, connected).
- **Unambiguous label:** "Toast" is both verb and noun → "Make toast". A custom icon is unclear for something used for the first time.
- **Tell and show:** text plus a visible state, in case the animation was missed. Questions to settle: tiny delay before un-highlighting so fast taps are seen? does it support double tap (which delays confirmation)?
- **Cancel:** don't reuse the same-looking button with a new label; a separate button, and test whether red is too much.
- **Sound:** often none. A two-part click (press and release) feels more satisfying; a tonal rise works as a "check". Long processes don't need a continuous sound; one clear sound at the end. Sounds should form a family (the app's voice). Four building blocks: timbre (material, character), pitch (perceived size), duration (short if repeated often), loudness (UI subtle; alarms unmissable).

## 33. Alerts, menus and pickers (*Writing Great Alerts*, WWDC17; *Design with iOS pickers, menus and actions*, WWDC20)

- **Alerts are disruptive by design:** only for errors, data access, and rare major updates; only if people need to know *now*. Not for settings, multiple choice, error codes or fixing preventable problems (show password rules on the form, block invalid characters). If it fills most of the screen, it shouldn't be an alert.
- **Structure:** title = the point in one sentence; message = brief cause; actions that take people where they need to go. Answers: what happened, why am I seeing this, how do I proceed. Name the specific file. Even following the rules, "Cancel download? … Cancel / OK" is ambiguous: always reread the result.
- **Menus from the button:** open next to the finger, no dimming, no "Cancel" item (tapping outside cancels). Uses: disambiguate (a clear "Add" asks "add what?"), navigate (long-press back shows history), select (with checkmarks), secondary actions behind "More". Never hide primary actions in "More"; long-press on the same button can hold related actions.
- **Destructive actions:** confirm in a different place from the action (a sheet at the bottom), so the finger's travel is the friction; not in a menu.
- **Dates and times:** a visible calendar and a typeable time beat wheels; a compact button showing the date opens the picker when it doesn't fit inline.

## 34. First launch, permissions and notifications (*Love at First Launch*, WWDC17; *Designing Notifications*, WWDC18)

- **Content first:** Jetsetter shows destinations on open and asks to register only at booking. A sign-up wall on first launch is "a landlord asking for your passport before you see the flat". Ideally no up-front instructions; if needed, interactive (Lara Croft GO teaches with its first two levels; Streaks teaches by filling rings and ends by creating your first habit).
- **Permissions when needed** (Strava asks for location on Record, photos on Add photo); if the app is worthless without one (Transit), ask on first launch and show the value the moment it's granted.
- **Notifications connect people or bring meaningful information**, never just an excuse to open the app (Dark Sky only when conditions change; "your food has arrived").
- **Permission:** not at first launch; explain in the app why notifications help and why on the lock screen; ask at the logical moment (after ordering; flight delays). Passive content (long reads, likes, promos) can be delivered quietly without asking (iOS provisional delivery); urgent content justifies asking.
- **Respect attention:** let people choose when (Headspace) and how often (CNN right after allowing); pause when they stop engaging (Duolingo). Granular settings by topic inside the app (NYT sections, ESPN by sport) so people don't switch everything off; link them from the system.
- **Grouping:** by app by default; threads only for genuinely different streams (conversations, sources). Podcasts groups all new episodes in one, not one per show.
- **A notification is a self-contained package to finish a task without opening the app** (like, accept an invite, rate and pay a ride, extend parking, "took all"). Time and place it (ticket on arrival at the venue; pickup reminder with when to leave).

## 35. Subscriptions (*Designing for Subscription Success*, tech talk)

- **Effortless, transparent, engaging before paying.**
- **Visible:** a persistent, tasteful subscribe button that fits the UI (NYT), or the offer at the moment of interest (HER shows it when you try to undo a swipe, a premium feature). Never styled as an ad or pop-up — those get dismissed by reflex. Always a way to subscribe from Settings/Account.
- **Friction data** (three top video apps): 3 taps → 61 % conversion, 4 → 48 %, 9 → 7 %. Personalization and extra details after subscribing.
- **The offer fits one glanceable view:** short value proposition, strong call to action, sign in for existing subscribers, restore purchase, clear price and terms, several plans.
- **Try before buying:** free trial (works for known brands), free app with a premium feature (Sleep Cycle shows Trends blurred as a teaser), or sampling (NYT: 10 articles a month, chosen by the reader).

## 36. Brand identity inside platform conventions (*Communicate your brand identity on iOS*, WWDC26)

- **Two layers:** the UI layer (navigation and actions) stays familiar and native; the content layer (imagery, video, words, motion) is the canvas for brand. Custom components only where they have the most impact; custom versions of utilitarian components (a home-made context menu) make an app look less native, even dated.
- **Color:** move it out of solid bars into the scrolling content; use it for meaning (tint on primary actions, badges, selected state). A refined dark palette: not supporting dark mode reads badly on a personal device.
- **Custom fonts must scale with the user's text size**, wrapping instead of truncating. System font variants (widths, rounded) can give enough identity.
- **Custom icons:** your style, but each platform's metaphor (NYT Cooking's share icon differs on iOS, Android and web); no detail that won't scale down.
- **Logo:** people know which app they're in; show it only on the home screen and let it fade on scroll (NYT Cooking).
- **Motion and performance are brand:** dropped frames and slow loads are felt even when people can't say why.

## 37. Choosing a typeface (*How to Pick a Custom Font*, WWDC17)

- **Two questions:** intended use (display or text) and the impression wanted. Describe faces by structure (cursive = dynamic, constructed = static) and stroke contrast.
- **Display:** high contrast and fine detail, used large, spaced tight. **Text:** low contrast, looser spacing at small sizes, no extreme weights or styles — "a good reading experience is one you don't notice" (Big Caslon vs Adobe Caslon Pro).
- **Style is read through association:** classic book faces feel literary because we met them in books; the geometric sans feels "fresh" but is ~100 years old. Don't pick by name (a face called "Sign Painter" for a sign painters' conference).
- **Pairing:** match apparent size (x-height and proportions) so you don't have to adjust point sizes by hand — compare candidates side by side at the same size. Contrast by weight (easiest, most coherent), by style (make the difference obvious in structure and contrast), or a strong display face with the system font. Start with two.

## 38. A global audience (*Designing for a Global Audience*, WWDC17)

- Between synonyms, pick the one closest across languages ("photo" over "picture"). If you can't translate everything: titles, key instructions, common terms and error messages first. Slang and idioms need context clues.
- Gestures (counting on fingers) and icons vary by country (post office: Japan Post logo, post horn, envelope); decide how local to be. People in icons: a simple silhouette includes more. Associations differ (owl: wisdom vs bad luck).
- Informal focus groups by language or culture when you can't travel.

## 39. Visual accessibility (*Visual Design and Accessibility*, WWDC19; *Make your app visually accessible*, WWDC20)

- **Text size:** every text that can grow, grows; use the full width; never truncate; scale icons with the text. At accessibility sizes, switch rows to stacked (icon on top, text full width).
- **Not color alone:** add shape (buttons with a background; a green check, yellow question mark, red cross instead of three colored dots — often better for everyone). If color *is* the game, offer a colorblind mode with symbols.
- **Contrast** ≥ 4.5:1 as the floor; give custom colors a high-contrast variant — darker in light mode, lighter in dark mode.
- **Motion:** about one in three people has some motion sensitivity. With reduced motion: no parallax, no idle micro-animations, no autoplay, slides become cross-fades. Autoplay video always has play/pause. Reduced transparency: blur becomes solid. Inverted colors: don't invert photos, video or app icons.
- **Test by turning each setting on**, one at a time.

## 40. Designing AI and ML features (*Designing Great ML Experiences*, WWDC19; *Design for intelligence*, WWDC20)

- **With ML you design how it works, not only the interface:** data, metrics, outputs, inputs.
- **Data decides behavior:** collect it on purpose for the experience you want (Portrait mode gathered diverse skin tones); don't just mirror the world or your current customers — that reinforces bias; design for the customers you want. Distrust benchmark datasets; update data as the product changes.
- **Metrics encode values:** what isn't measured gets sacrificed. "One in a million" (Face ID) hides that each failure is a person (twins) → communicate limits. Group failures by scenario and decide whether design or the model should fix them; storyboard the failure case, not just the happy path. If the experience feels bad and the metric says good, the metric is wrong. Time in app ≠ value (the App Store adds editorial picks so people aren't boxed in).
- **Outputs:** *multiple options* that genuinely differ (routes), with *attributions* to tell them apart (toll, highway); attributions state objective facts ("because you downloaded X"), never profile tastes or emotions; *cite the source* when reliability matters; *confidence* translated into an action (Hopper: "wait" or "buy now" and how much you'd save) or a *range* (Lyft: arrive between x and y), percentages only where people learned them (chance of rain); *low confidence → ask* (Photos asks to confirm a face); *limitations* explained in the moment with a tip (Memoji: face out of frame) and an alternative that meets the goal (no timer on Mac → offer a reminder).
- **Inputs:** *calibration* quick, essential, once (HomeCourt finds the hoop and asks for one shot), with intro, progress, help if stuck and a clear finish, editable later; *implicit feedback* — better patient and right than fast and useless (the keyboard silently resizes key targets); *explicit feedback* — prioritize the negative (positive is inferred from reading, saving, sharing), say "Suggest less" not "Dislike", let people choose what (source, sender, app), apply instantly and permanently; *corrections* through familiar controls (retype the word; an auto-crop offered as an editable starting point) and learn from them.
- **Intelligence as a platform convention:** the product "knows you" to accelerate a goal you already have or surface something at the right moment; the less effort, the better, and when it works nobody notices. Define the key repeatable actions with their parameters (order coffee: type, size); offer shortcuts inside the flow (after the order confirmation), never interrupting it. Data: after a first sharing suggestion people share twice as much; airlines saw 82 % of notification check-ins come from the system's suggestion.
- **Don't overload:** every attribution and feedback button costs attention.

## 41. Pointer and hover (*Design for the iPadOS pointer*, WWDC20; *Elevate the design of your iPad app*, WWDC25) — applies to hover on the web

- **Adaptive precision:** the pointer needs no more precision than the UI: three buttons are three regions. Text: line-level vertically, character-level horizontally. A calendar that rounds drags to 15-minute slots should *show* the snap while dragging, instead of silently turning 2:30 into 2:15.
- **Hover effect by size:** icon buttons without a background → a highlight shape behind them; medium items with a background → lift (scale + shadow); large items → hover (scale, shadow or tint) with the cursor still visible. Consistency within a group: a button with its own background inside a row of icon buttons uses the same effect as its neighbours; same highlight size across a group; no shadow without scale.
- **Hit area:** neither tiny (demands precision) nor huge (hard to leave); about 12 pt around bezeled items and 24 pt around unbezeled ones; no gaps between neighbouring targets, so the cursor doesn't flicker back between buttons. Lifted items must not have their shadow clipped.
- **Hover as intent:** reveal hidden toolbars when the pointer moves over them (Books); pointer movement reveals auto-hidden controls. Secondary click = context menu, instantly.
- **Don't change layout, density or add pointer-only features:** use the precision to make existing things faster (resize a column straight from its divider).
- **Custom cursors:** simple solid shapes (thin strokes get lost), visual size close to the default, a sensible anchor point (a target beats an eyedropper), communicate the action (the marker tip, not the marker); the same cursor for the same function across the app; never decorative. Two-finger gestures act on what's under the pointer, anchored to it.

## 42. Web details from Safari (*Design for Safari 15*, WWDC21; *Designing for iPhone X*, tech talk) — complements `mobile-native`

- **`theme-color` blends the browser chrome into the site:** use the header's color; a stripe of another color at the very top (a newsletter bar) breaks the flow; change it from JS for modes (theatre → dark). Check for a theme-color your favicon tool or CMS injected without you knowing. Put the fallback (light) meta first.
- **`<title>`:** content title first, site name after, so tabs can be told apart. High-resolution favicon, ideally with a transparent background.
- **Shared links:** an `og:title` written for that context and an `og:image` specific to each page (its hero image).
- **Text inside images** is still bad practice even if browsers can now read it: real HTML text and meaningful alt.
- **Fill the screen, keep controls safe:** no black bars; compose backgrounds so the key part survives any aspect ratio; controls away from rounded corners and the notch (things tucked into corners may need another treatment). Scrolling lists run to the bottom edge; fixed content stays inside the safe area with room around the home indicator; don't decorate the indicator. In landscape, centred symmetric layouts that don't jump depending on which side the notch is. Watch for padding + margin stacking when adding `env(safe-area-inset-*)`.

## 43. Large screens and desktop-like apps (*Designed for iPad*, WWDC20; *Elevate your tab and sidebar experience*, WWDC24; *Elevate the design of your iPad app*, WWDC25; *Size Classes and Core Components*, WWDC17) — useful for panels and web apps

- **Flatten navigation:** a sidebar with content beside it instead of full-screen transitions that leave empty space; drop targets already visible when dragging.
- **Show more:** Files moved to smaller icons and showed almost 3× as many, still readable and tappable.
- **Keep context:** rename inline (the other names stay visible as reference) instead of in a modal; a popover only if its arrow gives useful context — otherwise put the control at the same level as the content (calendar filters next to the events, instant result). On a phone, a modal is fine when there's no room.
- **Sidebar:** at the top, the same destinations as the tab bar (which remains in narrow layouts); below, long lists — especially user-made content (albums, playlists) — in collapsible sections; shortcuts to what matters, not the whole app; not for walking deep hierarchies (do that in the content area); an add button at the end of each configurable section; edit mode and drag to create shortcuts; never sidebar and tab bar in the same view; becomes an overlay when there's no room. Outline icons in the sidebar, filled in the tab bar. Unsure? Start with tabs that can turn into a sidebar.
- **Tabs customization:** fixed tabs (important, not customizable), customizable ones (reorder, drag in from the sidebar), pinned (search at the end); let people hide non-essential tabs. Tabs can be drop targets.
- **Resizing adapts to width, not orientation,** and never permanently rearranges the layout: return to the starting state when there's room again.
- **Documents:** opening a second one creates a new window instead of replacing the current one; windows get descriptive names (the document title).
- **Menus:** every action of the topic, ordered by frequency (not alphabetically), grouped, secondary ones in a submenu, with the same icon as in the app and shortcuts for frequent ones. **Never hide items or whole menus by context — dim them**: spatial memory breaks when menus change.
- **Inputs:** keyboard shortcuts for every common action ("if in doubt, add it"); modifiers with tap/click (Cmd = new tab, Shift = multi-select, Option-drag = copy); combine inputs (touch dial for the frame + pencil for drawing in Loom).
- **Always responsive:** pick a menu item by dragging while it's still appearing; scrolling outside an open menu closes it and scrolls at once. Then animations give context without making people wait.
- **Readable line length** on wide screens (narrower for small text); 2–3 text styles per screen; custom fonts need their own point size per style because proportions differ. Toolbar actions at the top on wide layouts, at the bottom on narrow ones.

## 44. App icons and glyphs (*App Icon Design* and *Designing Glyphs*, WWDC17)

- **Icon:** a recognizable metaphor, simplicity, emotional connection, lineage — don't change it every release, refine it (Keynote's podium since 2003). A family of apps shares metaphor and palette across platforms, glyphs with the same mass and ground plane.
- **Icon tests:** would it be understood without its name, as the only app on the screen? Look at it small, in a folder, among other icons, squinting (News: all edges of the paper visible, red showing). Different from the others in your category. Sketch by hand; revisit abandoned directions. Careful putting your UI inside the icon.
- **Glyph:** simple, monochrome, universal (a heart for "delicious", not a burger or a face, which can be inappropriate in some cultures). As a family: same optical weight (scale up the ones with less surface), same stroke width, optical centring (a play triangle nudged right, a share icon nudged up) with the padding baked into the asset. Stroke weight matched to the adjacent type (Airbnb); slightly larger and heavier in system spaces like quick actions.

## 45. Dark mode and a semantic color system (*What's New in iOS Design*, WWDC19)

- **Semantic colors by role:** primary/secondary/tertiary/quaternary label = hierarchy; primary/secondary/tertiary backgrounds. Dark isn't inverted: "the lights were dimmed"; grouped rows are lighter than their background in both modes.
- **Semi-transparent fills and separators** work over varied backgrounds; opaque greys where transparency creates illusions (intersecting grid lines, overlaps).
- **Base vs elevated backgrounds:** what's in front (a modal, a panel) is *lighter* in dark mode, because shadows barely separate on dark. Check contrast in the elevated state.
- **Custom accent:** two variants that work in both modes, ≥ 4.5:1. Materials of different thickness depending on how much separation is needed; text on them with vibrancy, not solid colors (they go muddy).
- **Large-title bars without background or shadow,** which appear only when content scrolls under them — not when things sit behind the bar or the UI is dense.
- **Card sheets:** the screen behind peeks out; swipe down to dismiss; block the gesture (bounce back and ask) when a decision is mandatory or data would be lost; keep the buttons anyway (discoverability, accessibility). Full screen for editing a photo or marking up. Modals are for switching modes, not for the animation; a detail view is a child (push).
- **Context menus on every object:** frequent commands first, groups with separators, destructive in red, with a preview; everything in them also available elsewhere.

## 46. Sound for notifications and UI (*Designing Sound*, WWDC17) — extends § 13 and § 32

- **A custom notification sound** if the app notifies often: recognizable (you know which app), matches the app's look, unobtrusive and repeatable (live with it for a week), clean but not abrasive, short (music ducks while it plays). Dark Sky's rain alert has a liquid quality without being literal rain; Messages is neutral because it can mean anything.
- **Process:** record real sources related to the theme, assemble candidates, try them on device, cut what grates.
- **UI sounds sparingly and much quieter;** keys can sound slightly different and get quieter when typing fast; the same haptic tap feels "sharper" or "softer" depending on the sound paired with it; sync sound and haptics to the millisecond (±10 ms is noticeable). Different sounds for forward and back transitions.
- **Silence is golden;** offer a switch to turn UI sounds off. Trim leading silence, background noise and abrupt cuts; filter lows the speaker can't play; test on phone, tablet and headphones.

## 47. Inclusive design in practice (*The practice of inclusive design* and *The process of inclusive design*, WWDC21) — extends § 23

- **Marketing screenshots and sample content:** not the first names and scenarios that come to mind (John, pizza, a kayak trip) — other names, holidays (Diwali), authors, foods. It welcomes more people and stands out.
- **Stereotypes in features:** family profiles as "father/mother/child" exclude single parents, same-sex parents, multigenerational homes → "family member", add as many as needed. Neutral default avatar. No ableist words ("insanely fast" → "ridiculously fast").
- **Screen reader:** labels say the function in context ("Account settings", not "gear shape 2"; "Remove favorite" with state); set the reading order (a primary button at the bottom may go first). With bold text on, thicken non-text elements too. Test in grayscale and with the sound off.
- **Language and culture:** idioms don't translate ("from A to Z" → "from beginning to end"); localize content, not just strings (beef recipes in India); red/green meanings change (stocks in mainland China).
- **Names:** accept hyphens, accents, any length; first/last name isn't universal (two surnames, family name first, no family name) → one "full name" field plus "what should we call you?". Gender: many options, write-your-own, public/private, editable — or don't ask if you don't need it.
- **Process:** consider it from the start, not at the end; test with diverse people; at release, fewer features that work for everyone; a dated plan for known gaps. After launch: read reviews, run one-to-one interviews for sensitive topics (open questions about specific moments, no solutions yet), show the fix back to those people. Photos Memories: "feature less" wasn't enough for some → "feature less / never feature"; a thumbs-down on a person who passed away hurts → a neutral icon. AI image descriptions kept gender-neutral.

## 48. Location privacy (*Design for location privacy*, WWDC20) — extends § 27

- **Control:** the app works with approximate location; show approximate data with its own symbol (a shaded area that fades as you zoom in); remove what can't be computed (ETAs, distances) rather than showing fake precision.
- **Transparency:** clear copy at the decision point; remind people what they share with a prominent status at first that becomes quieter once they act, with direct access to the setting.
- **Proportional value:** ask for precision only for the feature that needs it, when the person acts, right next to it (Maps adds "My Location" as an origin when asking for directions → one-time precise permission).

## 49. Prototyping with coding agents (*Create UI prototypes using agents in Xcode*, WWDC26) — extends § 31

- **Don't delegate judgment:** the agent is a collaborator; you decide.
- **A vague prompt** ("create a UI for a book club") yields an arbitrary layout and invented features that anchor you (feature creep). **A good prompt** lists the actual features, gives stylistic and emotional cues (the warmth of a coffee shop vs paper and typography) and asks for many variants, each with its own name and preview. Then remix ("A's standings board with B's cover image"). "Go wide, remix, repeat."
- **Make it feel lived in:** have the agent play a user with content plausible for the audience; think through edge cases yourself (no meeting scheduled; lists that grow without bound — members, messages, past books; long text: truncate or wrap?); keep sample data in a reusable file. It surfaced a missing empty state and account screen, descriptions overlapping the cover, a title redundant with the cover, a leaderboard too long → show your own rank + expand.
- **Tuning panels** built by the agent to dial springs, delays, staggers, states, colors and fonts; split the animation into named phases (shared vocabulary); put the panel beside the UI, not on top of it.

## 50. Comfort in motion (*Design considerations for vision and motion*, WWDC23) — extends § 14

- Avoid sustained oscillations (especially around 0.2 Hz); if unavoidable, low amplitude and semi-transparent, with a reduced-motion alternative.
- Large moving objects that fill much of the view become semi-transparent while moving. Camera moves: level horizon, no fast turns or pure rotation; change direction with a quick fade instead. Go from a dark screen to a bright one slowly. Long reading gets higher contrast; what shouldn't be looked at gets lower contrast or blur. Repeating patterns confuse depth: break them up.

## Quick Reference

| Need | Technique | Concrete value |
| --- | --- | --- |
| Default UI spring | Critically damped, no overshoot | `damping 1.0`, `response 0.3–0.4` |
| Momentum / flick spring | Under-damped, slight bounce | `damping ~0.8`, `response 0.3–0.4` |
| Gesture → spring velocity | Hand off release velocity | `gestureVelocity / (target − current)` if normalized |
| Flick landing point | Project momentum | `current + (v/1000)·d/(1−d)`, `d ≈ 0.998` |
| Interrupt cleanly | Start from presentation (live) value | read the on-screen transform |
| Avoid reversal "brick wall" | Carry velocity through re-target | spring that blends velocity |
| Decide reverse vs. commit | Snap to the point nearest the projected endpoint | at release |
| 1:1 drag | Pointer Events + capture | respect the grab offset |
| Feedback | On pointer-down, continuous | never only at the end |
| Boundary | Rubber-band, don't hard-stop | progressive resistance |
| Translucent chrome | `backdrop-filter` layer | content scrolls under |
| Type tracking | Size-specific, never fixed | tighten large text (`-0.02em`), body near `0` |
| Reduced motion | Cross-fade, not slide/spring | `@media (prefers-reduced-motion)` |

## Sources

| Talk | Id |
|---|---|
| WWDC18: Designing Fluid Interfaces | (developer.apple.com/videos/play/wwdc2018/803) |
| WWDC19: Designing Audio-Haptic Experiences | -hvClUdSlhA |
| WWDC20: The Details of UI Typography | (developer.apple.com/videos/play/wwdc2020/10175) |
| WWDC26: Principles of great design | Xa9L2yx_QH8 |
| WWDC25: Design foundations from idea to interface | dGcqqA3Sl-o |
| WWDC22: Explore navigation design for iOS | Kd02qR_LyA0 |
| WWDC21: Discoverable design | bTrxDPG6WP4 |
| WWDC26: Design intuitive search experiences | lx45sKEnZkU |
| WWDC22: Writing for interfaces | Nt5hlSLzhpo |
| WWDC24: Add personality to your app through UX writing | jWKBMTDdA8s |
| WWDC25: Make a big impact with small writing changes | iaafpzDJHS8 |
| WWDC22: Design app experiences with charts | 0N4o4TyGiU8 |
| WWDC22: Design an effective chart | qHnVSQkv8vQ |
| WWDC25: Principles of inclusive app design | pD43DI-VA20 |
| WWDC24: Enhance your UI animations and transitions | UDaNFV1Ll3E |
| WWDC26: Craft clear names for features and labels | UFZvFqg6few |
| WWDC25: Meet Liquid Glass | IrGYUq1mklk |
| WWDC25: Get to know the new design system | DS2ildqCrB0 |
| Design for Touch on Mac (2026) | 2cq3ytwLrLk |
| WWDC23: Make features discoverable with TipKit | yppA9-n0fL4 |
| WWDC25: Integrate privacy into your development process | uYBzcVClCe0 |
| WWDC26: Refine accessibility for custom controls | KZ0__d74oNA |
| Liquid Glass Showcase: Slack (Meet with Apple) | oZXdEL3UXsA |
| AllTrails: Momentum without a rewrite (Meet with Apple) | o7rEHJ6eRhA |
| Design with SwiftUI (Meet with Apple) | Y5dXhLPfJng |
| WWDC23: What's new in web apps | zPeveL6B_6w |
| WWDC26: Rediscover the HTML select element | ACsHgWwP9Io |
| WWDC26: Explore Retention Messaging in App Store Connect | jPhMM2enfUE |
| WWDC26: Enhance your presence on the App Store | VE8eCNBdVMk |
| Essential Design Principles (WWDC17/802) | developer.apple.com |
| Intentional Design (WWDC18/802) | developer.apple.com |
| Prototyping: Fake It Till You Make It (WWDC14/223) | developer.apple.com |
| Iterative UI Design (WWDC16/805) | developer.apple.com |
| 60-Second Prototyping (WWDC17/818) | developer.apple.com |
| Communication Between Designers and Engineers (WWDC17/809) | developer.apple.com |
| Presenting Design Work (WWDC18/811) | developer.apple.com |
| Design with SwiftUI (WWDC23/10115) | developer.apple.com |
| The Life of a Button (WWDC18/804) | developer.apple.com |
| Writing Great Alerts (WWDC17/813) | developer.apple.com |
| Design with iOS pickers, menus and actions (WWDC20/10205) | developer.apple.com |
| Love at First Launch (WWDC17/816) | developer.apple.com |
| Designing Notifications (WWDC18/806) | developer.apple.com |
| Designing for Subscription Success (tech talk 803) | developer.apple.com |
| Communicate your brand identity on iOS (WWDC26/251) | developer.apple.com |
| How to Pick a Custom Font (WWDC17/815) | developer.apple.com |
| Designing for a Global Audience (WWDC17/819) | developer.apple.com |
| Visual Design and Accessibility (WWDC19/244) | developer.apple.com |
| Make your app visually accessible (WWDC20/10020) | developer.apple.com |
| Designing Great ML Experiences (WWDC19/803) | developer.apple.com |
| Design for intelligence, parts 1–4 (WWDC20/10086, 10088, 10200, 10087) | developer.apple.com |
| Design for the iPadOS pointer (WWDC20/10640) | developer.apple.com |
| Design for Safari 15 (WWDC21/10029) | developer.apple.com |
| Designing for iPhone X (tech talk 801) | developer.apple.com |
| Designed for iPad (WWDC20/10206) | developer.apple.com |
| Elevate your tab and sidebar experience in iPadOS (WWDC24/10147) | developer.apple.com |
| Elevate the design of your iPad app (WWDC25/208) | developer.apple.com |
| Size Classes and Core Components (WWDC17/812) | developer.apple.com |
| App Icon Design (WWDC17/822) | developer.apple.com |
| Designing Glyphs (WWDC17/823) | developer.apple.com |
| What's New in iOS Design (WWDC19/808) | developer.apple.com |
| Designing Sound (WWDC17/803) | developer.apple.com |
| The practice of inclusive design (WWDC21/10275) | developer.apple.com |
| The process of inclusive design (WWDC21/10304) | developer.apple.com |
| Design for location privacy (WWDC20/10162) | developer.apple.com |
| Create UI prototypes using agents in Xcode (WWDC26/227) | developer.apple.com |
| Design considerations for vision and motion (WWDC23/10078) | developer.apple.com |

YouTube ids are from the Apple Developer channel; §§ 18–29 were read by transcript on 06/12/2026 (the last three talks feed the skills directly: select → `ux-craft/references/web.md`, retention and App Store → `apps-moviles`).
