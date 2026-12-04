import { licenseControl } from '@/lib/server/admin-license-controls';

export const POST = licenseControl('reset-devices');
