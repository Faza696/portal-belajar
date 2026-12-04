import 'server-only';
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

export async function getAuthorizedMaterialSource() {
  return (await getAccess()) ? fullSource : null;
}

export async function getMaterialSource() {
  return (await getAuthorizedMaterialSource()) ?? source;
}

export async function isPaidLesson(slugs: string[]) {
  return !source.getPage(slugs) && Boolean(fullSource.getPage(slugs));
}
