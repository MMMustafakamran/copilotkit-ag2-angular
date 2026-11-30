// HARNESS: own Angular app for the Headless UI page only. Its verbatim code can fail `ng serve`
// (TS2739 AbstractAgent when @copilotkit/angular's pinned @ag-ui/client differs from the one
// @copilotkit/core uses; FINDINGS.md minor notes), which would stop the whole main frontend from
// compiling. Isolated so the other pages can film; nothing here is patched.
import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideCopilotKit } from '@copilotkit/angular';

import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideRouter(routes),
    // quickstart : connect to copilot runtime start
    provideCopilotKit({
      runtimeUrl: 'http://localhost:8410/api/copilotkit', // HARNESS: doc says :8200, runtime runs on 8410 (workspace port plan)
    }),
    // quickstart : connect to copilot runtime end
  ],
};
