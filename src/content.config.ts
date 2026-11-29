import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const book = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/book' }),
  schema: z.object({
    order: z.number(),
    label: z.string(),
    name: z.string(),
    updated: z.string().optional(),
  }),
});

export const collections = { book };
