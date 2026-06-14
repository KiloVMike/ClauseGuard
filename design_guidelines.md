{
  "product": {
    "name": "Finance Agreement Analyzer (RAG)",
    "design_personality": {
      "attributes": [
        "professional",
        "trustworthy",
        "academic/ML-lab feel",
        "calm",
        "data-dense but breathable",
        "document-first"
      ],
      "north_star": "Make long, complex agreements feel scannable: clear hierarchy, strong clause navigation, and obvious risk signals without alarmist visuals."
    },
    "primary_user_tasks": [
      "Upload a PDF and see progress",
      "Read PDF while reviewing extracted clauses",
      "Click a clause to highlight it in the PDF",
      "Understand risk score quickly (gauge + breakdown)",
      "Ask questions in chat about the document",
      "Export analysis as PDF",
      "Switch light/dark mode"
    ]
  },

  "design_tokens": {
    "fonts": {
      "heading": {
        "google_font": "Space Grotesk",
        "fallback": "ui-sans-serif, system-ui",
        "usage": "Page titles, section headers, KPI labels"
      },
      "body": {
        "google_font": "IBM Plex Sans",
        "fallback": "ui-sans-serif, system-ui",
        "usage": "Body text, tables, form labels"
      },
      "mono": {
        "google_font": "IBM Plex Mono",
        "fallback": "ui-monospace, SFMono-Regular",
        "usage": "Clause IDs, page numbers, model metadata"
      },
      "implementation_notes_js": [
        "Add Google Fonts <link> tags in public/index.html (React .js project).",
        "Set body font in index.css; set headings via utility classes (font-[family]) or CSS variables.",
        "Avoid heavy font weights in dense tables; prefer 400/500 with increased letter spacing for labels."
      ]
    },

    "typography_scale_tailwind": {
      "h1": "text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight",
      "h2": "text-base md:text-lg font-medium text-muted-foreground",
      "section_title": "text-lg md:text-xl font-semibold tracking-tight",
      "kpi_value": "text-2xl md:text-3xl font-semibold tabular-nums",
      "body": "text-sm md:text-base leading-6",
      "small": "text-xs md:text-sm text-muted-foreground",
      "mono": "font-mono text-xs tracking-tight"
    },

    "color_system": {
      "notes": [
        "No purple for AI/chat accents (per rule).",
        "Use restrained ocean-blue + slate neutrals; risk colors are semantic and consistent across light/dark.",
        "Gradients only as subtle section background accents (<=20% viewport)."
      ],
      "css_variables": {
        "light": {
          "--background": "210 33% 98%",
          "--foreground": "222 47% 11%",
          "--card": "0 0% 100%",
          "--card-foreground": "222 47% 11%",
          "--popover": "0 0% 100%",
          "--popover-foreground": "222 47% 11%",

          "--primary": "205 78% 28%",
          "--primary-foreground": "210 40% 98%",

          "--secondary": "210 25% 96%",
          "--secondary-foreground": "222 47% 11%",

          "--muted": "210 25% 96%",
          "--muted-foreground": "215 16% 40%",

          "--accent": "198 65% 92%",
          "--accent-foreground": "205 78% 22%",

          "--border": "214 20% 90%",
          "--input": "214 20% 90%",
          "--ring": "205 78% 28%",

          "--destructive": "0 72% 51%",
          "--destructive-foreground": "210 40% 98%",

          "--radius": "0.75rem",

          "--risk-low": "152 45% 35%",
          "--risk-med": "38 85% 45%",
          "--risk-high": "0 72% 51%",
          "--risk-benefit": "170 55% 32%",

          "--surface-1": "0 0% 100%",
          "--surface-2": "210 25% 97%",
          "--surface-3": "210 20% 94%",

          "--shadow-color": "222 47% 11%"
        },
        "dark": {
          "--background": "222 47% 7%",
          "--foreground": "210 40% 98%",
          "--card": "222 47% 9%",
          "--card-foreground": "210 40% 98%",
          "--popover": "222 47% 9%",
          "--popover-foreground": "210 40% 98%",

          "--primary": "199 89% 60%",
          "--primary-foreground": "222 47% 11%",

          "--secondary": "222 35% 14%",
          "--secondary-foreground": "210 40% 98%",

          "--muted": "222 35% 14%",
          "--muted-foreground": "215 20% 70%",

          "--accent": "205 55% 18%",
          "--accent-foreground": "199 89% 70%",

          "--border": "222 30% 18%",
          "--input": "222 30% 18%",
          "--ring": "199 89% 60%",

          "--destructive": "0 62% 45%",
          "--destructive-foreground": "210 40% 98%",

          "--radius": "0.75rem",

          "--risk-low": "152 45% 55%",
          "--risk-med": "38 85% 60%",
          "--risk-high": "0 72% 60%",
          "--risk-benefit": "170 55% 55%",

          "--surface-1": "222 47% 9%",
          "--surface-2": "222 35% 12%",
          "--surface-3": "222 30% 16%",

          "--shadow-color": "0 0% 0%"
        }
      },
      "allowed_gradients": {
        "hero_background_only": [
          "radial-gradient(1200px circle at 15% 10%, rgba(56,189,248,0.18), transparent 55%)",
          "radial-gradient(900px circle at 85% 20%, rgba(14,116,144,0.14), transparent 60%)"
        ],
        "notes": [
          "Use as subtle overlays on page background only.",
          "Never apply to cards, tables, or reading areas.",
          "Keep combined gradient coverage under ~20% viewport."
        ]
      },
      "shadows": {
        "elevation_1": "0 1px 0 rgba(15,23,42,0.04), 0 8px 24px rgba(15,23,42,0.06)",
        "elevation_2": "0 1px 0 rgba(15,23,42,0.06), 0 16px 40px rgba(15,23,42,0.10)",
        "focus_ring": "0 0 0 3px rgba(56,189,248,0.35)"
      },
      "radius": {
        "card": "rounded-xl",
        "button": "rounded-lg",
        "pill": "rounded-full"
      },
      "spacing": {
        "page_padding": "px-4 sm:px-6 lg:px-8",
        "section_gap": "space-y-6 md:space-y-8",
        "panel_gap": "gap-3 md:gap-4",
        "dense_table_cell": "py-2 px-3"
      }
    }
  },

  "layout": {
    "grid": {
      "app_shell": {
        "desktop": "Topbar + content area; analysis page uses 12-col grid with resizable split",
        "analysis_page": {
          "structure": [
            "Topbar (sticky)",
            "Main: ResizablePanelGroup horizontal",
            "Left panel: PDF viewer",
            "Right panel: Tabs (Clauses / Summary Table / Chat)",
            "Optional bottom drawer on mobile for Chat"
          ],
          "tailwind": {
            "container": "min-h-[calc(100vh-56px)] grid grid-cols-1 lg:grid-cols-12 gap-4",
            "pdf_panel": "lg:col-span-7",
            "analysis_panel": "lg:col-span-5"
          }
        }
      },
      "responsive_rules": [
        "Mobile-first: default single column; PDF viewer collapses into a tab (Document / Analysis / Chat).",
        "On lg+: show side-by-side with resizable splitter.",
        "Keep primary CTA (Export / Re-run) in sticky topbar overflow menu on mobile."
      ]
    },
    "navigation": {
      "topbar": {
        "left": "App name + breadcrumb (Dashboard / Document Name)",
        "center": "Document status chip (Uploading/Analyzing/Ready) + last analyzed timestamp",
        "right": "Search clauses, Export button, Theme toggle, User menu (later)"
      },
      "dashboard_page": {
        "pattern": "Table-first list of analyzed documents with filters and quick actions",
        "empty_state": "Card with upload CTA + sample PDF link"
      }
    }
  },

  "components": {
    "component_path": {
      "shadcn_ui": [
        "/app/frontend/src/components/ui/button.jsx",
        "/app/frontend/src/components/ui/card.jsx",
        "/app/frontend/src/components/ui/badge.jsx",
        "/app/frontend/src/components/ui/progress.jsx",
        "/app/frontend/src/components/ui/tabs.jsx",
        "/app/frontend/src/components/ui/table.jsx",
        "/app/frontend/src/components/ui/scroll-area.jsx",
        "/app/frontend/src/components/ui/resizable.jsx",
        "/app/frontend/src/components/ui/separator.jsx",
        "/app/frontend/src/components/ui/skeleton.jsx",
        "/app/frontend/src/components/ui/dialog.jsx",
        "/app/frontend/src/components/ui/sheet.jsx",
        "/app/frontend/src/components/ui/tooltip.jsx",
        "/app/frontend/src/components/ui/sonner.jsx",
        "/app/frontend/src/components/ui/switch.jsx",
        "/app/frontend/src/components/ui/input.jsx",
        "/app/frontend/src/components/ui/textarea.jsx",
        "/app/frontend/src/components/ui/dropdown-menu.jsx",
        "/app/frontend/src/components/ui/command.jsx",
        "/app/frontend/src/components/ui/accordion.jsx"
      ],
      "flowbite_optional": [
        "Use only if needed for advanced table utilities; prefer shadcn Table first."
      ],
      "21st_dev_optional": [
        "Use for advanced dashboard cards or command palette patterns; keep styling consistent with tokens."
      ]
    },

    "page_level_components": {
      "home_landing": {
        "sections": [
          "Hero: value prop + upload CTA",
          "3-step workflow strip",
          "Feature bento grid",
          "Academic note: model limitations + privacy"
        ],
        "hero_layout": {
          "tailwind": "relative overflow-hidden rounded-2xl border bg-card p-6 sm:p-10 shadow-[var(--elevation-1)]",
          "background": "Use subtle radial gradients as absolute overlays + noise texture"
        },
        "primary_cta": {
          "component": "Button",
          "variant": "default",
          "class": "rounded-lg bg-primary text-primary-foreground hover:bg-primary/90",
          "data_testid": "home-upload-cta-button"
        }
      },

      "upload_page": {
        "dropzone": {
          "pattern": "Large dashed card with drag-drop + browse button + supported docs",
          "components": ["Card", "Button", "Progress"],
          "states": [
            "idle",
            "drag-over (border + subtle accent bg)",
            "uploading (progress + speed/size)",
            "processing (skeleton + status timeline)",
            "error (Alert)"
          ],
          "data_testids": {
            "dropzone": "pdf-upload-dropzone",
            "browse_button": "pdf-upload-browse-button",
            "progress": "pdf-upload-progress",
            "file_name": "pdf-upload-filename"
          }
        }
      },

      "analysis_page": {
        "split_view": {
          "components": ["ResizablePanelGroup", "ScrollArea", "Tabs", "Card"],
          "left_pdf": {
            "header": "Page controls + zoom + search",
            "body": "PDF canvas",
            "footer": "Selected clause chip + page number",
            "data_testids": {
              "pdf-panel": "analysis-pdf-panel",
              "pdf-zoom-in": "pdf-zoom-in-button",
              "pdf-zoom-out": "pdf-zoom-out-button",
              "pdf-search-input": "pdf-search-input"
            }
          },
          "right_analysis": {
            "top": "Risk score gauge + key metrics",
            "middle": "Clause risk cards list (click to highlight)",
            "bottom": "Tabs: Summary Table | Chat | Notes",
            "data_testids": {
              "analysis-panel": "analysis-right-panel",
              "risk-gauge": "risk-score-gauge",
              "clauses-list": "clauses-risk-list",
              "summary-table": "clause-summary-table",
              "chat-panel": "document-chat-panel"
            }
          }
        },

        "clause_risk_card": {
          "components": ["Card", "Badge", "Button", "Tooltip"],
          "visual": {
            "left_border": "Use a 3px left border color-coded by risk (low/med/high/beneficial)",
            "selected_state": "ring-2 ring-[hsl(var(--ring))] bg-accent/40",
            "hover": "hover:bg-muted/60"
          },
          "content": [
            "Clause title",
            "Risk badge",
            "Short rationale (2-3 lines)",
            "Citations (page/section) in mono",
            "Actions: Ask in chat, Copy quote"
          ],
          "data_testid": "clause-risk-card"
        },

        "risk_gauge": {
          "library": "recharts",
          "pattern": "Semi-circle radial gauge with needle + segmented arc",
          "colors": {
            "low": "hsl(var(--risk-low))",
            "med": "hsl(var(--risk-med))",
            "high": "hsl(var(--risk-high))"
          },
          "empty_state": "Skeleton gauge + 'Analyzing risk…'",
          "data_testid": "risk-score-gauge"
        },

        "summary_table": {
          "components": ["Table", "Badge", "Button", "DropdownMenu"],
          "behavior": [
            "Sortable columns: risk, page, clause type",
            "Row click selects clause and scrolls PDF",
            "Sticky header inside ScrollArea"
          ],
          "row_density": "Use dense_table_cell tokens; keep readable",
          "data_testids": {
            "table": "clause-summary-table",
            "sort-risk": "clause-table-sort-risk",
            "filter": "clause-table-filter"
          }
        },

        "chat": {
          "components": ["Card", "ScrollArea", "Textarea", "Button", "Badge"],
          "pattern": "Right panel tab; on mobile open as Sheet from bottom",
          "message_styles": {
            "user": "bg-primary text-primary-foreground rounded-2xl rounded-br-md",
            "assistant": "bg-muted text-foreground rounded-2xl rounded-bl-md border"
          },
          "streaming": "Render markdown with subtle code styling; show typing indicator skeleton lines",
          "data_testids": {
            "input": "document-chat-input",
            "send": "document-chat-send-button",
            "messages": "document-chat-messages"
          }
        }
      },

      "dashboard_page": {
        "document_list": {
          "components": ["Table", "Badge", "Input", "DropdownMenu"],
          "columns": ["Document", "Type", "Risk", "Last analyzed", "Actions"],
          "actions": ["Open", "Export", "Delete"],
          "data_testids": {
            "table": "documents-table",
            "search": "documents-search-input",
            "open": "documents-open-button"
          }
        }
      }
    },

    "buttons": {
      "style": "Professional / Corporate",
      "tokens": {
        "--btn-radius": "0.75rem",
        "--btn-shadow": "0 1px 0 rgba(15,23,42,0.06), 0 10px 24px rgba(15,23,42,0.10)",
        "--btn-press-scale": "0.98"
      },
      "variants": {
        "primary": {
          "tailwind": "rounded-lg bg-primary text-primary-foreground shadow-sm hover:bg-primary/90 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[hsl(var(--ring))] focus-visible:ring-offset-2",
          "data_testid_example": "primary-action-button"
        },
        "secondary": {
          "tailwind": "rounded-lg bg-secondary text-secondary-foreground border hover:bg-secondary/70",
          "data_testid_example": "secondary-action-button"
        },
        "ghost": {
          "tailwind": "rounded-lg hover:bg-muted",
          "data_testid_example": "ghost-action-button"
        },
        "danger": {
          "tailwind": "rounded-lg bg-destructive text-destructive-foreground hover:bg-destructive/90",
          "data_testid_example": "danger-action-button"
        }
      },
      "micro_interactions": [
        "On hover: subtle background shift + shadow increase (no transition: all).",
        "On press: scale-[0.98] with duration-100.",
        "On disabled: opacity-50 cursor-not-allowed."
      ]
    }
  },

  "motion": {
    "library": "framer-motion (recommended)",
    "install": "npm i framer-motion",
    "principles": [
      "Use motion to clarify state changes: upload -> analyzing -> ready.",
      "Prefer short, calm transitions (150–220ms).",
      "Avoid large bouncy easing; finance/legal should feel stable."
    ],
    "patterns": {
      "panel_enter": {
        "description": "Right analysis panel content fades + slides 6px on load",
        "framer": "initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.18 }}"
      },
      "clause_select": {
        "description": "Selected clause card animates ring + background",
        "css": "transition-colors duration-150"
      },
      "loading": {
        "description": "Skeleton shimmer for 30–60s analysis; progress timeline pulses",
        "components": ["Skeleton", "Progress"]
      }
    }
  },

  "data_visualization": {
    "libraries": [
      {
        "name": "recharts",
        "install": "npm i recharts",
        "usage": "Risk gauge, small trend sparkline for document risk over time"
      }
    ],
    "chart_rules": [
      "Use solid fills; no gradients on charts.",
      "Always label units and provide text alternative (aria-label + visible value).",
      "Use tabular-nums for numeric KPIs."
    ]
  },

  "pdf_viewer_and_highlighting": {
    "ui_pattern": {
      "controls": ["zoom", "page nav", "search", "fit width"],
      "highlighting": [
        "When a clause is clicked: highlight bounding boxes on PDF + scroll into view.",
        "Use a translucent highlight fill (accent) + 1px outline for contrast.",
        "Keep highlight color consistent across themes."
      ]
    },
    "highlight_colors": {
      "beneficial": "rgba(16,185,129,0.18)",
      "low": "rgba(34,197,94,0.14)",
      "medium": "rgba(245,158,11,0.18)",
      "high": "rgba(239,68,68,0.18)",
      "outline": "rgba(14,116,144,0.55)"
    }
  },

  "accessibility": {
    "requirements": [
      "WCAG AA contrast for text and interactive elements.",
      "Visible focus states: focus-visible:ring-2 + ring offset.",
      "Keyboard navigation: clause list, table rows, chat input, export menu.",
      "Reduced motion: respect prefers-reduced-motion (disable large entrance animations).",
      "Provide aria-labels for icon-only buttons (zoom, theme toggle)."
    ],
    "table_accessibility": [
      "Use <TableHead> for headers and ensure sort buttons have aria-sort.",
      "Row selection should be announced (aria-selected)."
    ]
  },

  "content_and_copy": {
    "tone": "Clear, neutral, academic. Avoid legal advice language.",
    "microcopy_examples": {
      "upload_helper": "Upload a finance agreement PDF. We’ll extract clauses, score risk, and let you query the document.",
      "analysis_disclaimer": "Model outputs are probabilistic and may be incomplete. Verify against the source document.",
      "empty_clauses": "No clauses detected yet. Try re-running extraction or upload a clearer scan."
    }
  },

  "image_urls": {
    "landing_hero_background": [
      {
        "url": "https://images.unsplash.com/photo-1659035260002-11d486d6e9f5?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwyfHxwcm9mZXNzaW9uYWwlMjBkb2N1bWVudCUyMGFuYWx5c2lzJTIwZGFzaGJvYXJkJTIwcGRmJTIwdmlld2VyfGVufDB8fHxibHVlfDE3Nzg5MzE1ODB8MA&ixlib=rb-4.1.0&q=85",
        "category": "hero",
        "description": "Subtle device/document photo for landing hero side (use with heavy blur + low opacity overlay)."
      }
    ],
    "dashboard_empty_state": [
      {
        "url": "https://images.unsplash.com/photo-1605512930578-a93be1839e4f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzh8MHwxfHNlYXJjaHwzfHxwcm9mZXNzaW9uYWwlMjBkb2N1bWVudCUyMGFuYWx5c2lzJTIwZGFzaGJvYXJkJTIwcGRmJTIwdmlld2VyfGVufDB8fHxibHVlfDE3Nzg5MzE1ODB8MA&ixlib=rb-4.1.0&q=85",
        "category": "empty_state",
        "description": "Paper/print texture for empty state illustration (crop tight, add monochrome filter)."
      }
    ]
  },

  "implementation_instructions_to_main_agent": {
    "global_css": [
      "Remove any centered App defaults; do not use .App { text-align:center }.",
      "Replace CRA default App.css usage; keep App.css minimal or delete unused logo styles.",
      "Update /app/frontend/src/index.css : override :root and .dark tokens to match the css_variables above.",
      "Add a subtle noise overlay utility: e.g., .noise { background-image: url('data:image/svg+xml,...'); opacity: 0.06; } (apply only to page backgrounds).",
      "Never use transition: all; use transition-colors, transition-shadow, transition-opacity as needed."
    ],
    "theme_toggle": [
      "Use shadcn Switch or Button + DropdownMenu.",
      "Persist theme in localStorage; toggle 'dark' class on <html>.",
      "Add data-testid=\"theme-toggle\"."
    ],
    "analysis_page_structure": [
      "Use ResizablePanelGroup from /components/ui/resizable.jsx for desktop split.",
      "On mobile: replace split with Tabs (Document / Analysis / Chat) using /components/ui/tabs.jsx.",
      "Use ScrollArea for clause list and chat messages to keep panels stable."
    ],
    "testing_attributes": [
      "Every button/input/tab trigger/table sort control must include data-testid.",
      "Use kebab-case describing role: e.g., data-testid=\"export-analysis-pdf-button\"."
    ]
  },

  "general_ui_ux_design_guidelines_appendix": "- You must **not** apply universal transition. Eg: `transition: all`. This results in breaking transforms. Always add transitions for specific interactive elements like button, input excluding transforms\n- You must **not** center align the app container, ie do not add `.App { text-align: center; }` in the css file. This disrupts the human natural reading flow of text\n- NEVER: use AI assistant Emoji characters like`🤖🧠💭💡🔮🎯📚🎭🎬🎪🎉🎊🎁🎀🎂🍰🎈🎨🎰💰💵💳🏦💎🪙💸🤑📊📈📉💹🔢🏆🥇 etc for icons. Always use **FontAwesome cdn** or **lucid-react** library already installed in the package.json\n\n **GRADIENT RESTRICTION RULE**\nNEVER use dark/saturated gradient combos (e.g., purple/pink) on any UI element.  Prohibited gradients: blue-500 to purple 600, purple 500 to pink-500, green-500 to blue-500, red to pink etc\nNEVER use dark gradients for logo, testimonial, footer etc\nNEVER let gradients cover more than 20% of the viewport.\nNEVER apply gradients to text-heavy content or reading areas.\nNEVER use gradients on small UI elements (<100px width).\nNEVER stack multiple gradient layers in the same viewport.\n\n**ENFORCEMENT RULE:**\n    • Id gradient area exceeds 20% of viewport OR affects readability, **THEN** use solid colors\n\n**How and where to use:**\n   • Section backgrounds (not content backgrounds)\n   • Hero section header content. Eg: dark to light to dark color\n   • Decorative overlays and accent elements only\n   • Hero section with 2-3 mild color\n   • Gradients creation can be done for any angle say horizontal, vertical or diagonal\n\n- For AI chat, voice application, **do not use purple color. Use color like light green, ocean blue, peach orange etc**\n\n</Font Guidelines>\n\n- Every interaction needs micro-animations - hover states, transitions, parallax effects, and entrance animations. Static = dead. \n   \n- Use 2-3x more spacing than feels comfortable. Cramped designs look cheap.\n\n- Subtle grain textures, noise overlays, custom cursors, selection states, and loading animations: separates good from extraordinary.\n   \n- Before generating UI, infer the visual style from the problem statement (palette, contrast, mood, motion) and immediately instantiate it by setting global design tokens (primary, secondary/accent, background, foreground, ring, state colors), rather than relying on any library defaults. Don't make the background dark as a default step, always understand problem first and define colors accordingly\n    Eg: - if it implies playful/energetic, choose a colorful scheme\n           - if it implies monochrome/minimal, choose a black–white/neutral scheme\n\n**Component Reuse:**\n\t- Prioritize using pre-existing components from src/components/ui when applicable\n\t- Create new components that match the style and conventions of existing components when needed\n\t- Examine existing components to understand the project's component patterns before creating new ones\n\n**IMPORTANT**: Do not use HTML based component like dropdown, calendar, toast etc. You **MUST** always use `/app/frontend/src/components/ui/ ` only as a primary components as these are modern and stylish component\n\n**Best Practices:**\n\t- Use Shadcn/UI as the primary component library for consistency and accessibility\n\t- Import path: ./components/[component-name]\n\n**Export Conventions:**\n\t- Components MUST use named exports (export const ComponentName = ...)\n\t- Pages MUST use default exports (export default function PageName() {...})\n\n**Toasts:**\n  - Use `sonner` for toasts\"\n  - Sonner component are located in `/app/src/components/ui/sonner.tsx`\n\nUse 2–4 color gradients, subtle textures/noise overlays, or CSS-based noise to avoid flat visuals."
}
