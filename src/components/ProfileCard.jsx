import {
  BadgeCheck,
  Calendar,
  Code2,
  Flag,
  Languages,
  Mail,
  MapPin,
  Phone,
  UserRound,
} from 'lucide-react';
import { profile } from '../data/portfolio.js';
import Reveal from './Reveal.jsx';

const details = [
  { icon: UserRound, label: 'Name', value: profile.name },
  { icon: Calendar, label: 'Date of birth', value: profile.dateOfBirth },
  { icon: Flag, label: 'Nationality', value: profile.nationality },
  { icon: Languages, label: 'Languages', value: profile.languages },
  { icon: Code2, label: 'Interests', value: profile.interests },
  { icon: BadgeCheck, label: 'Availability', value: profile.availability },
];

export default function ProfileCard() {
  return (
    <Reveal delay={160}>
      <aside className="rounded-[2rem] border border-white/10 bg-white/[0.055] p-5 shadow-panel backdrop-blur">
        <div className="overflow-hidden rounded-[1.45rem] border border-white/10 bg-zinc-950">
          <img
            src={profile.image}
            alt={`${profile.name} profile`}
            className="aspect-square w-full object-cover"
          />
        </div>

        <div className="mt-5">
          <p className="text-sm font-semibold uppercase tracking-[0.18em] text-amber-200">
            Information
          </p>
          <div className="mt-4 space-y-3">
            {details.map(({ icon: Icon, label, value }) => (
              <div
                key={label}
                className="flex gap-3 rounded-2xl border border-white/10 bg-zinc-950/50 p-3"
              >
                <span className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-teal-300/10 text-teal-200">
                  <Icon size={18} aria-hidden="true" />
                </span>
                <div className="min-w-0">
                  <p className="text-xs uppercase tracking-[0.16em] text-slate-500">{label}</p>
                  <p className="mt-1 break-words text-sm font-medium leading-6 text-slate-100">
                    {value}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </aside>
    </Reveal>
  );
}
