import styles from './PageSkeleton.module.css';

export type PageSkeletonVariant = 'belajar' | 'latihan' | 'uas' | 'beli' | 'leaderboard';

function Bar({ className = '' }: { className?: string }) {
  return <span className={`${styles.bar} ${className}`} />;
}

function HeaderSkeleton() {
  return (
    <div className={styles.header}>
      <Bar className={styles.eyebrow} />
      <Bar className={styles.title} />
      <Bar className={styles.subtitle} />
      <Bar className={styles.subtitleShort} />
    </div>
  );
}

function CardSkeleton({ lines = 3 }: { lines?: number }) {
  return (
    <div className={styles.card}>
      <Bar className={styles.cardTitle} />
      {Array.from({ length: lines }, (_, index) => (
        <Bar key={index} className={index === lines - 1 ? styles.lineShort : styles.line} />
      ))}
      <Bar className={styles.cardButton} />
    </div>
  );
}

export function PageSkeleton({ variant }: { variant: PageSkeletonVariant }) {
  return (
    <div
      className={variant === 'beli' ? styles.narrow : 'shell'}
      role="status"
      aria-label="Memuat halaman"
      aria-busy="true"
    >
      <div className={styles.page} aria-hidden="true">
        {variant === 'belajar' && (
          <>
            <HeaderSkeleton />
            <div className={styles.tabs}>
              <Bar className={styles.tab} />
              <Bar className={styles.tab} />
              <Bar className={styles.tab} />
            </div>
            <div className={styles.profileCard}>
              <Bar className={styles.avatar} />
              <div className={styles.profileLines}>
                <Bar className={styles.cardTitle} />
                <Bar className={styles.line} />
                <Bar className={styles.lineShort} />
              </div>
            </div>
            <div className={styles.grid}>
              <CardSkeleton />
              <CardSkeleton />
              <CardSkeleton />
            </div>
          </>
        )}
        {variant === 'latihan' && (
          <>
            <HeaderSkeleton />
            <div className={styles.list}>
              <CardSkeleton lines={2} />
              <CardSkeleton lines={2} />
              <CardSkeleton lines={2} />
            </div>
          </>
        )}
        {variant === 'uas' && (
          <>
            <HeaderSkeleton />
            <div className={styles.grid}>
              <CardSkeleton />
              <CardSkeleton />
            </div>
            <div className={styles.list}>
              <CardSkeleton lines={2} />
              <CardSkeleton lines={2} />
            </div>
          </>
        )}
        {variant === 'beli' && (
          <>
            <HeaderSkeleton />
            <div className={styles.steps}>
              <Bar className={styles.step} />
              <Bar className={styles.step} />
              <Bar className={styles.step} />
            </div>
            <CardSkeleton lines={4} />
          </>
        )}
        {variant === 'leaderboard' && (
          <>
            <HeaderSkeleton />
            <div className={styles.profileCard}>
              <Bar className={styles.avatar} />
              <div className={styles.profileLines}>
                <Bar className={styles.cardTitle} />
                <Bar className={styles.line} />
                <Bar className={styles.lineShort} />
              </div>
            </div>
            <div className={styles.table}>
              {Array.from({ length: 5 }, (_, index) => (
                <div key={index} className={styles.tableRow}>
                  <Bar className={styles.rank} />
                  <Bar className={styles.avatarSmall} />
                  <Bar className={styles.line} />
                  <Bar className={styles.score} />
                </div>
              ))}
            </div>
          </>
        )}
      </div>
    </div>
  );
}
