import { ArrowDown, ExternalLink, FileText, Send } from 'lucide-react';
import ContactSection from './components/ContactSection.jsx';
import EducationTimeline from './components/EducationTimeline.jsx';
import Navbar from './components/Navbar.jsx';
import ProfileCard from './components/ProfileCard.jsx';
import ProjectsGrid from './components/ProjectsGrid.jsx';
import Section from './components/Section.jsx';
import SkillsGrid from './components/SkillsGrid.jsx';
import Stats from './components/Stats.jsx';
import Reveal from './components/Reveal.jsx';
import { profile } from './data/portfolio.js';

export default function App() {
  return (
    <div className="min-h-screen overflow-x-hidden text-slate-100">
      <Navbar />

      <main>
        <section id="home" className="min-h-screen scroll-mt-24 px-5 pb-20 pt-28 sm:px-8 lg:px-12">
          <div className="mx-auto grid min-h-[calc(100vh-7rem)] w-full max-w-6xl items-center gap-10 lg:grid-cols-[1.15fr_0.85fr]">
            <div>
              <Reveal>
                <p className="mb-4 inline-flex items-center gap-2 rounded-full border border-white/10 bg-white/[0.055] px-4 py-2 text-sm font-medium text-teal-200">
                  <span className="h-2 w-2 rounded-full bg-teal-300" />
                  {profile.role}
                </p>
                <h1 className="max-w-4xl text-5xl font-black leading-tight text-white sm:text-6xl lg:text-7xl">
                  {profile.name}
                </h1>
                <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-300">{profile.headline}</p>
                <p className="mt-4 max-w-2xl leading-8 text-slate-400">{profile.summary}</p>
              </Reveal>

              <Reveal delay={120}>
                <div className="mt-8 flex flex-wrap gap-3">
                  <a
                    href={profile.resumeUrl}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex items-center justify-center gap-2 rounded-full bg-teal-300 px-6 py-3 font-semibold text-zinc-950 transition hover:bg-teal-200"
                  >
                    <FileText size={18} aria-hidden="true" />
                    Open Resume
                  </a>
                  <a
                    href="#contact"
                    className="inline-flex items-center justify-center gap-2 rounded-full border border-white/10 bg-white/[0.055] px-6 py-3 font-semibold text-white transition hover:border-amber-200/60 hover:bg-amber-200/10"
                  >
                    <Send size={18} aria-hidden="true" />
                    Contact Me
                  </a>
                </div>
              </Reveal>

              <div className="mt-9">
                <Stats />
              </div>

              <Reveal delay={260}>
                <div className="mt-8 flex flex-wrap items-center gap-3">
                  {profile.socials.map((social) => (
                    <a
                      key={social.label}
                      href={social.url}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-2 rounded-full border border-white/10 bg-zinc-950/70 px-4 py-2 text-sm font-medium text-slate-300 transition hover:border-teal-300/50 hover:text-white"
                    >
                      {social.label}
                      <ExternalLink size={14} aria-hidden="true" />
                    </a>
                  ))}
                </div>
              </Reveal>

              <Reveal delay={320}>
                <a
                  href="#education"
                  aria-label="Scroll to education"
                  title="Scroll to education"
                  className="mt-10 inline-flex h-12 w-12 items-center justify-center rounded-full border border-white/10 bg-white/[0.055] text-slate-200 transition hover:bg-white/10"
                >
                  <ArrowDown size={20} aria-hidden="true" />
                </a>
              </Reveal>
            </div>

            <ProfileCard />
          </div>
        </section>

        <Section
          id="education"
          eyebrow="Education"
          title="Academic Journey"
          description="A concise view of formal education, coursework, and continuous learning."
        >
          <EducationTimeline />
        </Section>

        <Section
          id="skills"
          eyebrow="Skills"
          title="Tools I Use To Build"
          description="A practical mix of frontend development, programming fundamentals, tools, and workplace skills."
        >
          <SkillsGrid />
        </Section>

        <Section
          id="projects"
          eyebrow="Projects"
          title="Selected Work"
          description="Project cards are ready for live links, source code links, screenshots, and updated descriptions."
        >
          <ProjectsGrid />
        </Section>

        <Section
          id="contact"
          eyebrow="Contact"
          title="Start A Conversation"
          description="Use the contact form or the direct details below to reach out."
          className="pb-28"
        >
          <ContactSection />
        </Section>
      </main>
    </div>
  );
}
