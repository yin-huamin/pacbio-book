import { defineConfig } from 'astro/config';

function rehypeLazyImages() {
  return (tree) => {
    const walk = (node) => {
      if (node.type === 'element' && node.tagName === 'img') {
        node.properties = { ...(node.properties || {}), loading: 'lazy', decoding: 'async' };
      }
      if (node.children) node.children.forEach(walk);
    };
    walk(tree);
  };
}

export default defineConfig({
  site: 'https://yin-huamin.github.io',
  base: '/pacbio-book/',
  markdown: {
    rehypePlugins: [rehypeLazyImages],
    shikiConfig: {
      theme: 'github-light',
      wrap: true,
    },
  },
  devToolbar: { enabled: false },
});
