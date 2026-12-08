import {chromium} from 'playwright';

export function launchBrowser() {
  return chromium.launch(process.env.BROWSER_CHANNEL ? {channel: process.env.BROWSER_CHANNEL} : {});
}
