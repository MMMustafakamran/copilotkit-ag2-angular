/**
 * Page id -> action. Pages not listed run the standard prompt-and-reply take (the Quickstart).
 * AG2 + Angular. Only working pages are filmed; a take that fails is not delivered.
 */
import { type ActionContext, type PageActionHandler, type PageRecordConfig } from '../core/types';
import { runStandardAction } from '../core/actions';
import { type Page } from 'playwright';

import { waitForPageReady } from '../core/page-ready';
import {
  runA2uiAction,
  runAgentReadonlyAction,
  runAttachmentsAction,
  runAuthPageAction,
  runCssAction,
  runFrontendToolsAction,
  runHeadlessThreadsAction,
  runHeadlessUiAction,
  runHitlPageAction,
  runInspectorPageAction,
  runInterruptAction,
  runMcpAppsAction,
  runOpenGenUiAction,
  runPrebuiltAction,
  runSharedStatePageAction,
  runSlotsAction,
  runSubagentsPageAction,
  runThreadsDrawerAction,
  runToolBasedAction,
  runToolRenderingAction,
  runVoicePageAction,
  runWebmcpAction,
} from './ag2.actions';

/** Keys are page ids from `config/pages.config.ts`. Doctor flags any orphans. */
export const ACTION_MAP: Record<string, PageActionHandler> = {
  'prebuilt-components': runPrebuiltAction,
  'multimodal-attachments': runAttachmentsAction,
  voice: runVoicePageAction, // spoken through the fake mic (fakeMicWav)
  'clf-css': runCssAction,
  'clf-slots': runSlotsAction,
  'clf-headless-ui': runHeadlessUiAction,
  'threads-drawer': runThreadsDrawerAction,
  'headless-threads': runHeadlessThreadsAction,
  'frontend-tools': runFrontendToolsAction,
  'gen-ui-tool-based': runToolBasedAction,
  'gen-ui-tool-rendering': runToolRenderingAction,
  a2ui: runA2uiAction,
  'mcp-apps': runMcpAppsAction,
  'open-generative-ui': runOpenGenUiAction,
  'shared-state': runSharedStatePageAction,
  'agent-readonly': runAgentReadonlyAction,
  'human-in-the-loop': runHitlPageAction,
  'use-interrupt': runInterruptAction,
  'headless-interrupts': runInterruptAction,
  webmcp: runWebmcpAction,
  'multi-agent-subagents': runSubagentsPageAction,
  auth: runAuthPageAction,
  inspector: runInspectorPageAction,
};

export async function executePageAction(
  page: Page,
  config: PageRecordConfig,
  rootPath: string,
  ctx: ActionContext,
): Promise<void> {
  // ng serve loads lazy route chunks on demand, so markup can be on screen before it is wired.
  await waitForPageReady(page, { label: config.id });

  const handler = ACTION_MAP[config.id] ?? runStandardAction;
  await handler(page, config, rootPath, ctx);
}
