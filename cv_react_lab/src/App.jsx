import { motion } from "framer-motion";
import { useEffect, useState } from "react";
import {
  education,
  experiences,
  languages,
  profile,
  skills,
} from "./data/cvData";

const fadeIn = {
  hidden: { opacity: 0, y: 16 },
  visible: { opacity: 1, y: 0 },
};

function Section({ title, children, delay = 0 }) {
  return (
    <motion.section
      className="glass-card"
      variants={fadeIn}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, amount: 0.2 }}
      transition={{ duration: 0.5, delay }}
    >
      <h2>{title}</h2>
      {children}
    </motion.section>
  );
}

export default function App() {
  const [achievements, setAchievements] = useState([]);
  const [achievementsStatus, setAchievementsStatus] = useState("Loading achievements...");
  const [newAchievement, setNewAchievement] = useState("");
  const [contactForm, setContactForm] = useState({ name: "", email: "", message: "" });
  const [contactStatus, setContactStatus] = useState("");

  useEffect(() => {
    async function loadAchievements() {
      try {
        const response = await fetch("/api/achievements");
        if (!response.ok) {
          throw new Error("Failed to load achievements");
        }
        const payload = await response.json();
        setAchievements(payload.items || []);
        setAchievementsStatus("");
      } catch (error) {
        setAchievementsStatus(
          "Could not load backend achievements. Start Flask API at 127.0.0.1:5050."
        );
      }
    }
    loadAchievements();
  }, []);

  async function submitAchievement(event) {
    event.preventDefault();
    if (!newAchievement.trim()) {
      return;
    }
    try {
      const response = await fetch("/api/achievements", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: newAchievement }),
      });
      const payload = await response.json();
      if (!response.ok) {
        throw new Error(payload.error || "Request failed");
      }
      setAchievements(payload.items || []);
      setNewAchievement("");
      setAchievementsStatus("Achievement added successfully.");
    } catch (error) {
      setAchievementsStatus(String(error.message || error));
    }
  }

  async function submitContact(event) {
    event.preventDefault();
    setContactStatus("Sending...");
    try {
      const response = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(contactForm),
      });
      const payload = await response.json();
      if (!response.ok) {
        throw new Error(payload.error || "Request failed");
      }
      setContactStatus(payload.message);
      setContactForm({ name: "", email: "", message: "" });
    } catch (error) {
      setContactStatus(String(error.message || error));
    }
  }

  return (
    <main className="page">
      <motion.div
        className="hero"
        initial={{ opacity: 0, scale: 0.98 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.6 }}
      >
        <div className="hero-content">
          <p className="badge">Modern CV Lab</p>
          <h1>{profile.name}</h1>
          <p className="subtitle">{profile.title}</p>
          <div className="meta">
            <span>{profile.location}</span>
            <span>{profile.email}</span>
            <span>{profile.phone}</span>
          </div>
        </div>
      </motion.div>

      <Section title="Profile Snapshot" delay={0.1}>
        <div className="grid two">
          <p>
            Birth date: <strong>{profile.birthDate}</strong>
          </p>
          <p>
            Nationality: <strong>{profile.nationality}</strong>
          </p>
        </div>
      </Section>

      <Section title="Current Achievements" delay={0.12}>
        <form className="inline-form" onSubmit={submitAchievement}>
          <input
            type="text"
            value={newAchievement}
            onChange={(event) => setNewAchievement(event.target.value)}
            placeholder="Add a current achievement..."
          />
          <button type="submit">Add</button>
        </form>
        {achievementsStatus ? <p className="status-text">{achievementsStatus}</p> : null}
        <div className="grid three">
          {achievements.map((item) => (
            <article key={item} className="achievement-card">
              <p>{item}</p>
            </article>
          ))}
        </div>
      </Section>

      <Section title="Experience Timeline" delay={0.14}>
        <div className="timeline">
          {experiences.map((exp) => (
            <article key={`${exp.company}-${exp.period}`} className="timeline-item">
              <p className="period">{exp.period}</p>
              <h3>{exp.role}</h3>
              <p className="company">{exp.company}</p>
              <ul>
                {exp.bullets.map((bullet) => (
                  <li key={bullet}>{bullet}</li>
                ))}
              </ul>
            </article>
          ))}
        </div>
      </Section>

      <Section title="Education" delay={0.16}>
        <div className="timeline">
          {education.map((item) => (
            <article key={`${item.degree}-${item.period}`} className="timeline-item">
              <p className="period">{item.period}</p>
              <h3>{item.degree}</h3>
              <p className="company">{item.place}</p>
            </article>
          ))}
        </div>
      </Section>

      <Section title="Skills" delay={0.18}>
        <div className="chip-list">
          {skills.map((skill) => (
            <span key={skill} className="chip">
              {skill}
            </span>
          ))}
        </div>
      </Section>

      <Section title="Languages" delay={0.2}>
        <div className="grid two">
          {languages.map((lang) => (
            <article key={lang.name} className="language-card">
              <h3>{lang.name}</h3>
              <p>{lang.level}</p>
            </article>
          ))}
        </div>
      </Section>

      <Section title="Send a Request (Flask API)" delay={0.22}>
        <form className="contact-form" onSubmit={submitContact}>
          <input
            type="text"
            placeholder="Your name"
            value={contactForm.name}
            onChange={(event) =>
              setContactForm((prev) => ({ ...prev, name: event.target.value }))
            }
          />
          <input
            type="email"
            placeholder="Your email"
            value={contactForm.email}
            onChange={(event) =>
              setContactForm((prev) => ({ ...prev, email: event.target.value }))
            }
          />
          <textarea
            placeholder="Message"
            value={contactForm.message}
            onChange={(event) =>
              setContactForm((prev) => ({ ...prev, message: event.target.value }))
            }
          />
          <button type="submit">Send Request</button>
        </form>
        {contactStatus ? <p className="status-text">{contactStatus}</p> : null}
      </Section>
    </main>
  );
}
