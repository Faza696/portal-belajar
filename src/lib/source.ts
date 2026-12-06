import 'server-only';
import { cache } from 'react';
import { loader, update } from 'fumadocs-core/source';
import { docs } from '../../.source/server';
import { getAccess } from '@/lib/access';

const lessonSource = update(docs.toFumadocsSource())
  .files((files) => files.filter((file) => file.type === 'page' && file.path.split('/')[1] === 'materi'))
  .build();
// update mutates the source, so the public filter needs a separate object.
const publicSource = update({ ...lessonSource })
  .files((files) => files.filter((file) => file.type === 'page' && file.data.gratis === true))
  .build();

export const source = loader({ baseUrl: '/belajar', source: publicSource });
const fullSource = loader({ baseUrl: '/belajar', source: lessonSource });

// React.cache deduplicates these lookups within a single request render
// (layout, page, and metadata often ask for the same source). The access
// check itself stays per-request, so no user data is shared across users.
export const getAuthorizedMaterialSource = cache(async () => {
  return (await getAccess()) ? fullSource : null;
});

export const getMaterialSource = cache(async () => {
  return (await getAuthorizedMaterialSource()) ?? source;
});
