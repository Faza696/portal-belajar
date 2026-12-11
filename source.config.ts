import { defineConfig, defineDocs } from 'fumadocs-mdx/config';
import { pageSchema } from 'fumadocs-core/source/schema';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import { z } from 'zod';

const site = process.env.SITE === 'umum' ? 'umum' : 'statistika';

export const docs = defineDocs({
  dir: `content/${site}`,
  meta: { files: ['**/{*.{json,yaml},meta{,.*}.{js,ts}}', '!**/soal/**'] },
  docs: { schema: pageSchema.extend({
    gratis: z.boolean().default(false),
    urutan: z.number().int().positive().optional(),
    estimasi_menit: z.number().int().positive(),
    ujian: z.enum(['pra-uts', 'uas']).optional(),
  }) },
});

export default defineConfig({
  mdxOptions: {
    remarkPlugins: [remarkMath],
    // Render display math before syntax highlighting processes code blocks.
    // output: 'html' membuang duplikasi tree MathML agar beban RAM build & ukuran halaman turun tajam.
    rehypePlugins: (defaults) => [[rehypeKatex, { output: 'html' }], ...defaults],
  },
});
