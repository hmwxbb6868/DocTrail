import Markdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

const markdownPlugins = [remarkGfm];

export default function AssistantMessage({ content }) {
  return <div className="assistant-markdown"><Markdown remarkPlugins={markdownPlugins} skipHtml>{content}</Markdown></div>;
}
