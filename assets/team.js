/* ============================================================
   TEAM — hosts and advisors
   ------------------------------------------------------------
   group : "host" (top section) or "advisor" (advisor grid)
   id    : used in the profile link → profile.html?id=<id>
   photo : path to a photo in assets/team/ (square works best,
           at least 600x600). Leave "" to show initials.
   short : one-line summary for the card
   bio   : full profile — an array of paragraphs
   expertise : short tags
   creds : certifications, service, training (optional)
   links : [{ label, url }] (optional)
   ============================================================ */
window.LGS_TEAM = [
  {
    group: "host", id: "john-kurisko", name: "John Kurisko", role: "Host & Founder",
    photo: "", location: "New York",
    short: "Founder of Last Grid Standing. 26+ years as a professional trader and founder of DayTradingRadio.com.",
    bio: [
      "John Kurisko is the founder and host of Last Grid Standing. For more than 26 years he has made his living as a professional trader, reading risk, planning for worst-case scenarios and staying disciplined when markets go into chaos.",
      "In 2007 he founded DayTradingRadio.com, a live trading education platform that has taught more than 15,000 traders. Last Grid Standing applies the same mindset to everyday life: prepare before you need to, manage risk, and have a plan for when the system fails.",
      "[ADD: John's personal preparedness background: what got you into it, skills, experience, homestead, hunting, etc.]"
    ],
    expertise: ["Risk management", "Crisis planning", "Grid-down preparedness", "Self-reliance"],
    creds: ["Founder, DayTradingRadio.com (2007)", "26+ years as a professional trader", "Taught 15,000+ traders"],
    links: []
  },
  {
    group: "host", id: "co-host", name: "[CO-HOST NAME]", role: "Co-Host",
    photo: "", location: "",
    short: "[One-line summary of the co-host's background.]",
    bio: ["[Add the co-host's full bio: background, experience and what they bring to the show.]"],
    expertise: ["[Expertise 1]", "[Expertise 2]", "[Expertise 3]"],
    creds: [],
    links: []
  },
  {
    group: "advisor", id: "advisor-medical", name: "[ADVISOR NAME]", role: "Medical Advisor",
    photo: "", location: "",
    short: "[e.g. Paramedic / ER nurse / wilderness medicine instructor.]",
    bio: ["[Advisor bio.]"], expertise: ["Trauma care", "Wilderness medicine"], creds: [], links: []
  },
  {
    group: "advisor", id: "advisor-security", name: "[ADVISOR NAME]", role: "Security & Defense Advisor",
    photo: "", location: "",
    short: "[e.g. Military veteran / law enforcement / firearms instructor.]",
    bio: ["[Advisor bio.]"], expertise: ["Home defense", "Firearms training"], creds: [], links: []
  },
  {
    group: "advisor", id: "advisor-homestead", name: "[ADVISOR NAME]", role: "Homesteading & Food Advisor",
    photo: "", location: "",
    short: "[e.g. Homesteader / farmer / food preservation expert.]",
    bio: ["[Advisor bio.]"], expertise: ["Food storage", "Gardening", "Preservation"], creds: [], links: []
  },
  {
    group: "advisor", id: "advisor-bushcraft", name: "[ADVISOR NAME]", role: "Bushcraft & Wilderness Advisor",
    photo: "", location: "",
    short: "[e.g. Survival instructor / hunter / tracker.]",
    bio: ["[Advisor bio.]"], expertise: ["Bushcraft", "Hunting", "Foraging"], creds: [], links: []
  },
  {
    group: "advisor", id: "advisor-power", name: "[ADVISOR NAME]", role: "Off-Grid Power Advisor",
    photo: "", location: "",
    short: "[e.g. Electrician / solar installer.]",
    bio: ["[Advisor bio.]"], expertise: ["Solar", "Generators", "Battery systems"], creds: [], links: []
  },
  {
    group: "advisor", id: "advisor-comms", name: "[ADVISOR NAME]", role: "Communications Advisor",
    photo: "", location: "",
    short: "[e.g. Licensed ham radio operator / emergency comms volunteer.]",
    bio: ["[Advisor bio.]"], expertise: ["Ham radio", "GMRS", "Emergency comms"], creds: [], links: []
  }
];
