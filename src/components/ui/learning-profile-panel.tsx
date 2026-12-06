'use client';

import Link from 'next/link';
import { useEffect, useState, type FormEvent } from 'react';
import { getLearningTier, LEARNING_TIERS, parseNickname, XP_BY_SOURCE, type LeaderboardSnapshot } from '@/lib/learning-profile';
import { syncLearning } from '@/lib/learning-client';
import styles from './learning-profile.module.css';

type AvatarChoice = 'male' | 'female';

function readAvatarChoice(): AvatarChoice {
  try {
    return window.localStorage.getItem('portal_user_avatar') === 'female' ? 'female' : 'male';
  } catch {
    return 'male';
  }
}

export function LearningProfilePanel({ site, full = false }: { site: string; full?: boolean }) {
  const [avatar, setAvatar] = useState<AvatarChoice>('male');
  const [board, setBoard] = useState<LeaderboardSnapshot | null>(null);
  const [name, setName] = useState('');
  const [notice, setNotice] = useState('');
  const [saving, setSaving] = useState(false);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    const syncAvatar = () => setAvatar(readAvatarChoice());
    syncAvatar();
    const onStorage = (event: StorageEvent) => {
      if (event.key && event.key !== 'portal_user_avatar') return;
      syncAvatar();
    };
    window.addEventListener('portal-avatar-change', syncAvatar);
    window.addEventListener('storage', onStorage);
    return () => {
      window.removeEventListener('portal-avatar-change', syncAvatar);
      window.removeEventListener('storage', onStorage);
    };
  }, []);
  useEffect(() => {
    let active = true;
    function refresh() {
      syncLearning(site).then(value => {
        if (active) { setBoard(value); setNotice(''); }
      }).catch(() => { if (active) setNotice('Peringkat belum bisa dimuat.'); });
    }
    refresh();
    window.addEventListener('focus', refresh);
    window.addEventListener('online', refresh);
    return () => { active = false; window.removeEventListener('focus', refresh); window.removeEventListener('online', refresh); };
  }, [site, attempt]);

  async function save(event: FormEvent) {
    event.preventDefault();
    const valid = parseNickname(name);
    if (!valid) { setNotice('Gunakan 2–24 karakter. Awali dengan huruf atau angka.'); return; }
    setSaving(true);
    try {
      setBoard(await syncLearning(site, valid));
      setNotice('Nama tersimpan.');
      setName('');
    } catch { setNotice('Nama belum tersimpan. Silakan coba lagi.'); }
    finally { setSaving(false); }
  }

  const user = board?.profile;
  const xp = user?.xp ?? 0;
  const tier = getLearningTier(xp);
  const nextTier = LEARNING_TIERS.find(row => row.minimum > xp);
  const xpPct = nextTier ? Math.min(100, Math.max(0, ((xp - tier.minimum) / (nextTier.minimum - tier.minimum)) * 100)) : 100;
  return <section className={styles.panel} aria-label="Profil belajar">
    {full ? <>
      <h2>{user?.nickname ?? 'Profil belajar'}</h2>
      {board && <>
        <div className={styles.summary}><span className={styles.badge}>{tier.label}</span><strong>{xp} XP</strong></div>
        {nextTier ? <div>
          <progress aria-label={'Progres menuju ' + nextTier.label} value={xp - tier.minimum} max={nextTier.minimum - tier.minimum} />
          <p>{nextTier.minimum - xp} XP lagi menuju {nextTier.label}</p>
        </div> : <p>Level tertinggi tercapai.</p>}
        {user?.rank ? <strong>Peringkat #{user.rank} dari {board.total} siswa</strong> : <p>Daftarkan nama untuk masuk peringkat.</p>}
      </>}
    </> : <div className={styles.compact}>
      <div className={styles.compactHead}>
        <img
          className={styles.avatarImg}
          src={avatar === 'female' ? '/avatars/female.jpg' : '/avatars/male.jpg'}
          alt=""
          width={52}
          height={52}
        />
        <div className={styles.compactMeta}>
          <h2>{user?.nickname ?? 'Profil belajar'}</h2>
          {board && <div className={styles.summary}><span className={styles.badge}>{tier.label}</span><strong>{xp} XP</strong></div>}
        </div>
        {board && user?.rank ? <span className={styles.rankBadge}>Peringkat #{user.rank}</span> : null}
      </div>
      {board && (nextTier ? <div className={styles.xpBlock}>
        <div
          className={styles.xpBar}
          role="progressbar"
          aria-label={'Progres menuju ' + nextTier.label}
          aria-valuemin={tier.minimum}
          aria-valuemax={nextTier.minimum}
          aria-valuenow={xp}
        >
          <div className={styles.xpBarFill} style={{ width: `${xpPct}%` }} />
        </div>
        <p className={styles.xpLabel}>{xp} / {nextTier.minimum} XP menuju {nextTier.label}</p>
      </div> : <p>Level tertinggi tercapai.</p>)}
      {board && !user?.rank && <p>Daftarkan nama untuk masuk peringkat.</p>}
    </div>}
    <p role="status">{notice || (!board ? 'Memuat profil…' : '')}</p>
    {!board && notice && <button onClick={() => setAttempt(value => value + 1)}>Coba lagi</button>}
    {!full ? <Link className={styles.compactLink} href="/leaderboard">Buka profil dan peringkat →</Link> : board && <>
      <form onSubmit={save}>
        <label htmlFor="student-name">{user?.nickname ? 'Ganti nama' : 'Nama di papan peringkat'}</label>
        <div><input id="student-name" autoComplete="nickname" required maxLength={24} value={name} onChange={e => setName(e.target.value)} />
        <button disabled={saving}>{saving ? 'Menyimpan…' : 'Simpan nama'}</button></div>
      </form>
      <p>Setiap materi yang kamu tandai selesai bernilai {XP_BY_SOURCE.read} XP. Setiap soal yang kamu jawab benar bernilai {XP_BY_SOURCE.correct} XP. Masing-masing dihitung sekali.</p>
      <h2>Peringkat keseluruhan</h2>
      {board.mode === 'demo' && <p>Mode demo. Baris bertanda “Contoh” memakai data simulasi.</p>}
      <div className={styles.scroll} tabIndex={0} role="region" aria-label="Tabel peringkat">
        <table><thead><tr><th>Peringkat</th><th>Nama</th><th>Level</th><th>XP</th></tr></thead>
        <tbody>{board.entries.map((row, i) => <tr key={i} data-own={row.isYou}><td>#{row.rank}</td>
          <th scope="row">{row.nickname}{row.isYou && ' (Kamu)'}{row.isDemo && ' (Contoh)'}</th>
          <td><span className={styles.badge}>{getLearningTier(row.xp).label}</span></td><td>{row.xp}</td></tr>)}</tbody></table>
      </div>
      {board.entries.length === 0 && <p>Belum ada siswa terdaftar.</p>}
    </>}
  </section>;
}
