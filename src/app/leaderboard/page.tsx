import { SiteHeader } from '@/components/ui/site-header';
import { LearningProfilePanel } from '@/components/ui/learning-profile-panel';
import { SITE } from '@/config/sites';

export const metadata = { title: 'Profil dan peringkat siswa' };
export default function LeaderboardPage() {
  return <><SiteHeader /><main id="konten-utama" className="shell">
    <header className="page-intro"><h1>Profil dan peringkat siswa</h1></header>
    <LearningProfilePanel site={SITE} full />
  </main></>;
}
