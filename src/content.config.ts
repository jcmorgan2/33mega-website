import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
    author: z.string().default('33Mega'),
    tag: z.string().default('News'),
    image: z.string().optional(),
    imageAlt: z.string().optional(),
    imageWidth: z.number().positive().default(960),
    imageHeight: z.number().positive().default(540),
    animation: z.string().optional(),
    tone: z.enum(['default', 'engineering']).default('default'),
  }),
});

export const collections = { news };
