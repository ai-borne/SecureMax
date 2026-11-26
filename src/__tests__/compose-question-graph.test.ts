/**
 * The FastAPI service reads the question graph at runtime from /question-graph
 * (GRAPH_DIR = /app/../question-graph). Its build context is ai-service/, so the
 * folder only exists if compose mounts it; without it every audit start 500s.
 */

import fs from 'fs';
import path from 'path';

const compose = fs.readFileSync(path.join(process.cwd(), 'docker-compose.yml'), 'utf-8');

/** Text of one top-level service block (two-space indented key). */
function serviceBlock(name: string): string {
  const match = compose.match(new RegExp(`^  ${name}:\\n((?:(?:    .*)?\\n)+)`, 'm'));
  return match?.[1] ?? '';
}

describe('docker-compose question graph', () => {
  it.each(['fastapi', 'seed'])('mounts it read-only into %s', (service) => {
    expect(serviceBlock(service)).toContain('./question-graph:/question-graph:ro');
  });
});
