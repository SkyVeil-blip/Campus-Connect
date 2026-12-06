---
name: "CampusLoop"
description: "Crisp campus editorial design system for a zero-login college event hub with instant role switching and high-retention event discovery."
---

## Overview

CampusLoop is a high-energy, zero-friction college event connecting platform designed for maximum student retention and effortless campus participation. Its aesthetic blends warm editorial paper surfaces with deep varsity teal and vibrant tangerine accents, creating an inviting, approachable, and fast-scanning experience across Student discovery, Organizer event creation, and Admin reporting views.

## Colors

The palette pairs a warm paper `#FAF9F6` canvas with deep varsity teal (`#005C55`) for primary actions and vibrant tangerine (`#9D4300` / `#FD761A`) for live RSVP streaks, trending badges, and retention highlights.

- **Primary:** Deep varsity teal for primary CTAs, active navigation pills, and registration confirmations.
- **Secondary:** Warm tangerine for trending event badges, live capacity indicators, and featured highlights.
- **Surfaces:** Warm paper (`#FAF9F6`) base with crisp white (`#FFFFFF`) elevated cards and subtle neutral tonal steps (`#F4F3F1`, `#EFEEEB`).

```yaml
colors:
  accent: "#FD761A"
  success: "#15803D"
  on-success: "#FFFFFF"
  warning: "#B45309"
  on-warning: "#FFFFFF"
  light:
    primary: "#005C55"
    on-primary: "#FFFFFF"
    primary-container: "#0F766E"
    on-primary-container: "#FFFFFF"
    secondary: "#9D4300"
    on-secondary: "#FFFFFF"
    secondary-container: "#FFEDE6"
    on-secondary-container: "#552100"
    tertiary: "#7F4025"
    on-tertiary: "#FFFFFF"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#FAF9F6"
    on-background: "#1A1C1A"
    surface: "#FAF9F6"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F4F3F1"
    surface-container: "#EFEEEB"
    surface-container-high: "#E9E8E5"
    surface-container-highest: "#E3E2E0"
    on-surface: "#1A1C1A"
    surface-variant: "#D9E5E2"
    on-surface-variant: "#3E4947"
    outline: "#6E7977"
    outline-variant: "#BDC9C6"
  dark:
    primary: "#80D5CB"
    on-primary: "#003733"
    primary-container: "#0F766E"
    on-primary-container: "#A3FAEF"
    secondary: "#FFB690"
    on-secondary: "#552100"
    secondary-container: "#EC6A06"
    on-secondary-container: "#421800"
    tertiary: "#FFB598"
    on-tertiary: "#552007"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#121412"
    on-background: "#E3E2E0"
    surface: "#121412"
    surface-container-lowest: "#0D0F0D"
    surface-container-low: "#1A1C1A"
    surface-container: "#1F201E"
    surface-container-high: "#292A29"
    surface-container-highest: "#343533"
    on-surface: "#E3E2E0"
    surface-variant: "#3E4947"
    on-surface-variant: "#BDC9C6"
    outline: "#889391"
    outline-variant: "#3E4947"
```

## Typography

**Outfit** brings geometric punch and friendly campus energy to display headlines and section titles. **Work Sans** keeps event descriptions, filters, and form labels crisp and legible. **JetBrains Mono** renders database user IDs, attendee counts, and endpoint metrics with tabular precision.

```yaml
typography:
  display-lg:
    fontFamily: "Outfit"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 50px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Outfit"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Outfit"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Outfit"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.15px
  headline-sm:
    fontFamily: "Outfit"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Work Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Work Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Work Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Work Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Work Sans"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.25px
  mono-md:
    fontFamily: "JetBrains Mono"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "JetBrains Mono"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop-first **Fixed-Max-Width Grid** (`1280px` max container) with a 12-column layout, `24px` gutters, and `24px` page margins. A strict `4px` / `8px` spacing scale keeps card internals tight (`16px`–`20px`) while giving generous `32px`–`48px` breathing room between major sections.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy relies on **tonal surface steps** (`surface` → `surface-container-low` → `surface-container-lowest`) paired with subtle `1px` `outline-variant` borders on interactive dropdowns and cards. Hovering an event card lifts it slightly with a soft, low-opacity warm shadow rather than heavy drop shadows.

## Shapes

Soft campus geometry: `16px` (`lg`) corners on event cards and feature banners, `12px` (`md`) on dropdown menus and modals, and `9999px` (`full`) pill shapes on primary buttons, category filter chips, and role/ID selector pills.

```yaml
rounded:
  sm: 6px
  DEFAULT: 10px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Interactions feel snappy and rewarding to encourage event registration. Button presses and pill toggles respond in `120ms`; dropdowns and event creation drawers enter with a smooth `220ms` decelerating curve. Only `transform`, `opacity`, and color are animated.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Energetic, clear, and campus-native—never stiff or corporate.
- **Capitalization:** Sentence case for headings, buttons, and filter chips; uppercase monospace only for database IDs (`STU-1042`, `ORG-208`, `ADM-001`).
- **Action labels:** Concrete verbs (`Register Now`, `Publish Event`, `Export Report`, `Switch Role`).
- **Numbers:** Tabular numerals (`tabular-nums`) for all seat counts, attendance rates, and timestamps.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Dropdown Menu** → `@components/dropdown-menu.html` — `dropdown-menu-standard`, `dropdown-menu-with-icon`, `dropdown-menu-with-submenu`
- **Tabs** → `@components/tabs.html` — `tabs-horizontal`, `tabs-with-icon`
