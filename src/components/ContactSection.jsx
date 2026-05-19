import { Mail, MapPin, Phone, Send } from 'lucide-react';
import { useState } from 'react';
import { profile } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

const initialForm = {
  name: '',
  email: '',
  message: '',
};

export default function ContactSection() {
  const [form, setForm] = useState(initialForm);

  const updateField = (event) => {
    setForm((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  };

  const sendMessage = (event) => {
    event.preventDefault();

    const subject = 'Portfolio Contact Request';
    const body = [
      'Hello Piyush,',
      '',
      'I found your portfolio and would like to connect with you.',
      '',
      `Name: ${form.name}`,
      `Email: ${form.email}`,
      '',
      'Message:',
      form.message,
      '',
      'Regards,',
      form.name,
    ].join('\n');
    const params = new URLSearchParams({
      view: 'cm',
      fs: '1',
      to: profile.email,
      su: subject,
      body,
    });

    window.open(`https://mail.google.com/mail/?${params.toString()}`, '_blank', 'noopener,noreferrer');
  };

  return (
    <div className="grid gap-6 lg:grid-cols-[0.85fr_1.15fr]">
      <Reveal>
        <div className="rounded-3xl border border-white/10 bg-white/[0.055] p-6 shadow-panel">
          <h3 className="text-2xl font-bold text-white">Let&apos;s Connect</h3>
          <p className="mt-4 leading-7 text-slate-300">
            Reach out for projects, internships, freelance work, or collaboration.
          </p>

          <div className="mt-6 space-y-3">
            {[
              { icon: Mail, label: profile.email, href: `mailto:${profile.email}` },
              { icon: Phone, label: profile.phone, href: `tel:${profile.phone.replace(/\s/g, '')}` },
              { icon: MapPin, label: profile.address, href: '#home' },
            ].map(({ icon: Icon, label, href }) => (
              <a
                key={label}
                href={href}
                className="flex items-center gap-3 rounded-2xl border border-white/10 bg-zinc-950/60 p-4 text-slate-200 transition hover:border-teal-300/40 hover:text-white"
              >
                <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-amber-300/10 text-amber-200">
                  <Icon size={18} aria-hidden="true" />
                </span>
                <span className="break-all text-sm font-medium">{label}</span>
              </a>
            ))}
          </div>
        </div>
      </Reveal>

      <Reveal delay={140}>
        <form
          onSubmit={sendMessage}
          className="rounded-3xl border border-white/10 bg-white/[0.055] p-6 shadow-panel"
        >
          <div className="grid gap-4 sm:grid-cols-2">
            <label className="block">
              <span className="text-sm font-medium text-slate-300">Name</span>
              <input
                required
                name="name"
                value={form.name}
                onChange={updateField}
                className="mt-2 w-full rounded-2xl border border-white/10 bg-zinc-950/70 px-4 py-3 text-white outline-none transition placeholder:text-slate-600 focus:border-teal-300"
                placeholder="Your name"
              />
            </label>
            <label className="block">
              <span className="text-sm font-medium text-slate-300">Gmail</span>
              <input
                required
                type="email"
                name="email"
                value={form.email}
                onChange={updateField}
                className="mt-2 w-full rounded-2xl border border-white/10 bg-zinc-950/70 px-4 py-3 text-white outline-none transition placeholder:text-slate-600 focus:border-teal-300"
                placeholder="yourgmail@gmail.com"
              />
            </label>
          </div>

          <label className="mt-4 block">
            <span className="text-sm font-medium text-slate-300">Message</span>
            <textarea
              required
              name="message"
              rows="7"
              value={form.message}
              onChange={updateField}
              className="mt-2 w-full resize-none rounded-2xl border border-white/10 bg-zinc-950/70 px-4 py-3 text-white outline-none transition placeholder:text-slate-600 focus:border-teal-300"
              placeholder="Write your message"
            />
          </label>

          <button
            type="submit"
            className="mt-5 inline-flex items-center justify-center gap-2 rounded-full bg-teal-300 px-6 py-3 font-semibold text-zinc-950 transition hover:bg-teal-200"
          >
            <Send size={18} aria-hidden="true" />
            Send Message
          </button>
        </form>
      </Reveal>
    </div>
  );
}
