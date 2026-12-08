'use client';

import Image from 'next/image';
import Link from 'next/link';
import { useEffect, useRef, useState, type FormEvent } from 'react';
import { Check } from 'lucide-react';
import { getLearningTier, LEARNING_TIERS, parseNickname, XP_BY_SOURCE, type LeaderboardSnapshot } from '@/lib/learning-profile';
import { LearningRequestError, syncLearning } from '@/lib/learning-client';
import { AVATAR_CHANGE_EVENT, AVATAR_SRC, AVATAR_STORAGE_KEY, usePortalAvatar, type PortalAvatar } from './profile-avatar-button';
import styles from './learning-profile.module.css';

const AVATAR_CHOICES: { value: PortalAvatar; label: string }[] = [
  { value: 'male', label: 'Cowok' },
  { value: 'female', label: 'Cewek' },
];

export function LearningProfilePanel({ site, full = false }: { site: string; full?: boolean }) {
  const [board, setBoard] = useState<LeaderboardSnapshot | null>(null);
  const [name, setName] = useState('');
  const [notice, setNotice] = useState('');
  const [saving, setSaving] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [draftAvatar, setDraftAvatar] = useState<PortalAvatar | null>(null);
  const [avatarSaved, setAvatarSaved] = useState(false);
  const savedTimer = useRef<number | undefined>(undefined);
  const avatar = usePortalAvatar();
  useEffect(() => () => window.clearTimeout(savedTimer.current), []);
  useEffect(() => {
    let active = true;
    function refresh() {
      syncLearning(site).then(value => {
        if (active) { setBoard(value); setNotice(''); }
      }).catch((error: unknown) => {
        if (!active) return;
        const status = error instanceof LearningRequestError ? error.status : 0;
        setNotice(status === 429
          ? 'Terlalu banyak permintaan. Tunggu sebentar, lalu coba lagi.'
          : status >= 500
            ? 'Layanan peringkat sedang tidak tersedia. Coba lagi nanti.'
            : 'Peringkat belum bisa dimuat.');
      });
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
    } catch (error: unknown) {
      const status = error instanceof LearningRequestError ? error.status : 0;
      setNotice(status === 429
        ? 'Terlalu banyak percobaan. Tunggu sebentar, lalu coba lagi.'
        : 'Nama belum tersimpan. Silakan coba lagi.');
    }
    finally { setSaving(false); }
  }

  function chooseAvatar(value: PortalAvatar) {
    try { window.localStorage.setItem(AVATAR_STORAGE_KEY, value); } catch { /* penyimpanan tidak tersedia */ }
    window.dispatchEvent(new Event(AVATAR_CHANGE_EVENT));
  }

  const pickerAvatar = draftAvatar ?? avatar;
  const avatarDirty = draftAvatar !== null && draftAvatar !== avatar;

  function saveAvatar() {
    if (!avatarDirty || !draftAvatar) return;
    chooseAvatar(draftAvatar);
    setDraftAvatar(null);
    setAvatarSaved(true);
    window.clearTimeout(savedTimer.current);
    savedTimer.current = window.setTimeout(() => setAvatarSaved(false), 2500);
  }

  const user = board?.profile;
  const xp = user?.xp ?? 0;
  const tier = getLearningTier(xp);
  const nextTier = LEARNING_TIERS.find(row => row.minimum > xp);
  const progressPct = nextTier ? Math.min(100, Math.max(0, ((xp - tier.minimum) / (nextTier.minimum - tier.minimum)) * 100)) : 100;
  const noticeKind = notice === 'Nama tersimpan.' ? 'success' : notice ? 'error' : undefined;
  return <section className={styles.panel} aria-label="Profil belajar">
    <div className={styles.profileHead}>
      <Image
        className={full ? styles.avatarLg : styles.avatarSm}
        src={AVATAR_SRC[avatar]}
        alt=""
        width={full ? 72 : 44}
        height={full ? 72 : 44}
      />
      <div className={styles.profileMeta}>
        <h2>{user?.nickname ?? 'Profil belajar'}</h2>
        {board && <div className={styles.summary}>
          <span className={styles.badge}>{tier.label}</span>
          <strong className={styles.xpTotal}>{xp} XP</strong>
          {user?.rank ? <span className={styles.rankBadge}>Peringkat #{user.rank}</span> : null}
        </div>}
      </div>
    </div>
    {board && <>
      {nextTier ? <div className={styles.progressBlock}>
        <div
          className={styles.progressTrack}
          role="progressbar"
          aria-label={'Progres menuju ' + nextTier.label}
          aria-valuemin={0}
          aria-valuemax={nextTier.minimum - tier.minimum}
          aria-valuenow={xp - tier.minimum}
        >
          <div className={styles.progressFill} style={{ width: progressPct + '%' }} />
        </div>
        <p>{nextTier.minimum - xp} XP lagi menuju {nextTier.label}</p>
      </div> : <p>Level tertinggi tercapai.</p>}
      {user?.rank ? <strong>Peringkat #{user.rank} dari {board.total} siswa</strong> : <p>Daftarkan nama untuk masuk peringkat.</p>}
    </>}
    <p role="status" data-kind={noticeKind} className={styles.notice}>{notice || (!board ? 'Memuat profil…' : '')}</p>
    {!board && !notice && (
      <div className={styles.loadingSkeleton} aria-hidden="true">
        <span className={styles.skeletonBar} />
        <span className={styles.skeletonBarShort} />
      </div>
    )}
    {!board && notice && <div className={styles.errorActions}>
      <button type="button" onClick={() => setAttempt(value => value + 1)}>Coba lagi</button>
      {!full && <Link className={styles.profileLink} href="/leaderboard">Buka profil dan peringkat →</Link>}
    </div>}
    {!full ? (board ? <Link className={styles.profileLink} href="/leaderboard">Buka profil dan peringkat →</Link> : null) : board && <>
      <div className={styles.picker}>
        <h3>Pilih Avatar</h3>
        <div className={styles.pickerRow} role="group" aria-label="Pilih avatar">
          {AVATAR_CHOICES.map(choice => {
            const selected = pickerAvatar === choice.value;
            return <button
              key={choice.value}
              type="button"
              className={styles.pickBtn}
              data-selected={selected}
              aria-pressed={selected}
              onClick={() => { setDraftAvatar(choice.value); setAvatarSaved(false); }}
            >
              <Image src={AVATAR_SRC[choice.value]} alt="" width={56} height={56} />
              <span>{choice.label}</span>
              {selected && <span className={styles.pickCheck} aria-hidden="true"><Check size={13} strokeWidth={3.5} /></span>}
            </button>;
          })}
        </div>
        <div className={styles.pickerActions}>
          <button type="button" className={styles.saveAvatarBtn} disabled={!avatarDirty} onClick={saveAvatar}>Simpan avatar</button>
          {avatarSaved && <span className={styles.savedNote} role="status"><Check size={14} strokeWidth={3} aria-hidden="true" /> Tersimpan</span>}
          {avatarDirty && <span className={styles.draftNote}>Belum disimpan</span>}
        </div>
      </div>
      <form onSubmit={save}>
        <label htmlFor="student-name">{user?.nickname ? 'Ganti nama' : 'Nama di papan peringkat'}</label>
        <div className={styles.nameRow}><input id="student-name" autoComplete="nickname" required maxLength={24} value={name} onChange={e => setName(e.target.value)} />
        <button disabled={saving}>{saving ? 'Menyimpan…' : 'Simpan nama'}</button></div>
      </form>
      <p>Setiap materi yang kamu tandai selesai bernilai {XP_BY_SOURCE.read} XP. Setiap soal yang kamu jawab benar bernilai {XP_BY_SOURCE.correct} XP. Masing-masing dihitung sekali.</p>
      <h2>Peringkat keseluruhan</h2>
      {board.mode === 'demo' && <p>Mode demo. Baris bertanda “Contoh” memakai data simulasi.</p>}
      {board.entries.length > 0 && (
        <ol className={styles.podium} aria-label="Podium tiga peringkat teratas">
          {board.entries.slice(0, 3).map(row => (
            <li key={row.rank} className={styles.podiumCard} data-rank={row.rank} data-own={row.isYou}>
              <span className={styles.podiumMedal} aria-hidden="true">{row.rank === 1 ? '🥇' : row.rank === 2 ? '🥈' : '🥉'}</span>
              <span className={styles.podiumRank}>#{row.rank}</span>
              <strong className={styles.podiumName} title={row.nickname}>{row.nickname}</strong>
              {row.isYou && <span className={styles.youBadge}>Kamu</span>}
              {row.isDemo && <span className={styles.demoTag}>Contoh</span>}
              <span className={styles.podiumXp}>{row.xp} XP</span>
              <span className={styles.podiumMeta}>{row.readCount} materi · {row.correctCount} soal</span>
            </li>
          ))}
        </ol>
      )}
      <div className={styles.scroll} tabIndex={0} role="region" aria-label="Tabel peringkat">
        <table><thead><tr><th>Peringkat</th><th>Nama</th><th className={styles.levelCell}>Level</th><th className={styles.numCell}>Materi Selesai</th><th className={styles.numCell}>Soal Benar</th><th className={styles.xpCell}>XP</th></tr></thead>
        <tbody>{board.entries.map((row, i) => <tr key={i} data-own={row.isYou}><td>{row.rank <= 3
          ? <span className={styles.medal} data-rank={row.rank} aria-label={'Peringkat ' + row.rank}>#{row.rank}</span>
          : '#' + row.rank}</td>
          <th scope="row">
            <span className={styles.nameCell}>
              <span className={styles.nameText} title={row.nickname}>{row.nickname}</span>
              {row.isYou && <span className={styles.youBadge}>Kamu</span>}
              {row.isDemo && <span className={styles.demoTag}>Contoh</span>}
            </span>
          </th>
          <td className={styles.levelCell}><span className={styles.badge}>{getLearningTier(row.xp).label}</span></td><td className={styles.numCell}>{row.readCount}</td><td className={styles.numCell}>{row.correctCount}</td><td className={styles.xpCell}>{row.xp}</td></tr>)}</tbody></table>
      </div>
      {board.entries.length === 0 && <p role="status">Belum ada siswa di papan peringkat. Isi nama panggilan di atas untuk menjadi yang pertama.</p>}
    </>}
  </section>;
}
