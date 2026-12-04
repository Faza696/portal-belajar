import { redirect } from 'next/navigation';
import { site } from '@/config/sites';
import { isAdmin } from '@/lib/server/admin-auth';
import { Login } from '@/components/admin/Account';
import styles from '@/components/admin/admin.module.css';

export default async function AdminLogin() {
  if (await isAdmin()) redirect('/admin');
  return (
    <main className={styles.login}>
      <p className={styles.site}>{site.name}</p>
      <h1>Masuk sebagai admin</h1>
      <Login />
    </main>
  );
}
