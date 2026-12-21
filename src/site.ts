// Contact details and profile links, used by the home page, llms.txt, and the
// structured data. Change them here and every page picks them up.
export const CONTACT = {
  email: 'zain.m.haq@gmail.com',
  linkedin: 'https://www.linkedin.com/in/zain-haq/',
  github: 'https://github.com/zainmhaq',
  resume: '/zain-haq-resume.pdf',
};

/** Used in page metadata, structured data, and llms.txt. */
export const TAGLINE = 'Documentation, content strategy, and knowledge systems';
export const DESCRIPTION =
  'Portfolio of Zain Haq: technical and operational documentation, content strategy, and software for content review. Based in Seattle, with experience at Amazon and H2O.ai.';

export const SOURCE_REPO = 'https://github.com/zainmhaq/zainhaq-portfolio';

/** A URL as people would type it: no scheme, no "www.", no trailing slash. */
export const displayUrl = (url: string) =>
  url.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '');
