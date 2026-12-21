// Contact details and profile links, used by the home page, llms.txt, and the
// structured data. Change them here and every page picks them up.
export const CONTACT = {
  email: 'zain.m.haq@gmail.com',
  linkedin: 'https://www.linkedin.com/in/zain-haq/',
  github: 'https://github.com/zainmhaq',
  resume: '/zain-haq-resume.pdf',
};

/** Who Zain is, in one line and in two sentences. Used in page metadata and llms.txt. */
export const TAGLINE = 'Writing, content strategy, and AI review tools';
export const DESCRIPTION =
  'Zain Haq writes the information people rely on and builds the tools that keep it accurate. He has more than seven years of experience and works at Amazon in Seattle.';

export const SOURCE_REPO = 'https://github.com/zainmhaq/zainhaq-portfolio';

/** A URL as people would type it: no scheme, no "www.", no trailing slash. */
export const displayUrl = (url: string) =>
  url.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '');
