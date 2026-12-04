import { NextRequest, NextResponse } from 'next/server';
import { privateHeaders } from '@/lib/access';
import { getAuthorizedMaterialSource } from '@/lib/source';

export const dynamic = 'force-dynamic';

export async function GET(request: NextRequest) {
  const source = await getAuthorizedMaterialSource();
  if (!source) {
    return NextResponse.json({ error: 'Masuk untuk mengakses pencarian.' }, { status: 401, headers: privateHeaders });
  }
  const query = request.nextUrl.searchParams.get('query')?.trim().toLocaleLowerCase('id') ?? '';
  const pages = source.getPages();
  const results = query && query.length <= 100 ? pages.flatMap(({ url, data }) => {
    const matches = [
      { id: url, url, type: 'page', content: data.title },
      ...data.toc.map(({ url: anchor, title }) => ({
        id: url + anchor, url: url + anchor, type: 'heading', content: typeof title === 'string' ? title : '',
      })),
      { id: url + ':description', url, type: 'text', content: data.description ?? '' },
    ];
    return matches.filter(({ content }) => content.toLocaleLowerCase('id').includes(query));
  }).slice(0, 30) : [];
  return NextResponse.json(results, { headers: privateHeaders });
}
