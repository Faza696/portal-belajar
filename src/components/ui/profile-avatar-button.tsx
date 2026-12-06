'use client';

import Image from 'next/image';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useEffect, useState } from 'react';

export type PortalAvatar = 'male' | 'female';

export const AVATAR_STORAGE_KEY = 'portal_user_avatar';
export const AVATAR_CHANGE_EVENT = 'portal-avatar-change';
export const AVATAR_SRC: Record<PortalAvatar, string> = {
  male: '/avatars/male.jpg',
  female: '/avatars/female.jpg',
};

export function readStoredAvatar(): PortalAvatar {
  try {
    return window.localStorage.getItem(AVATAR_STORAGE_KEY) === 'female' ? 'female' : 'male';
  } catch {
    return 'male';
  }
}

export function usePortalAvatar(): PortalAvatar {
  const [avatar, setAvatar] = useState<PortalAvatar>('male');
  useEffect(() => {
    const sync = () => setAvatar(readStoredAvatar());
    sync();
    window.addEventListener(AVATAR_CHANGE_EVENT, sync);
    window.addEventListener('storage', sync);
    return () => {
      window.removeEventListener(AVATAR_CHANGE_EVENT, sync);
      window.removeEventListener('storage', sync);
    };
  }, []);
  return avatar;
}

export function ProfileAvatarButton() {
  const avatar = usePortalAvatar();
  const pathname = usePathname();
  const active = pathname === '/leaderboard';
  return (
    <Link
      href="/leaderboard"
      className="profile-avatar-btn"
      aria-label="Profil & Peringkat"
      title="Profil & Peringkat"
      aria-current={active ? 'page' : undefined}
      data-active={active}
    >
      <Image src={AVATAR_SRC[avatar]} alt="" width={36} height={36} priority={false} />
    </Link>
  );
}
