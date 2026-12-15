# Security policy

This extension runs on Qualys pages and clicks elements for you in a new tab, so security reports get priority.

## Reporting a problem

Please don't open a public issue for a security problem. Use GitHub's private reporting instead: on this repository, go to **Security**, then **Report a vulnerability**.

Include what you found, how to reproduce it, and what an attacker could do with it. Don't include real Qualys tenant data.

You'll get a reply within a week. Once a fix is published, the report can be made public, with credit if you want it.

## In scope

- A page getting the extension to open a tab on a non-Qualys site, or on a different origin than the page you clicked on
- Page or Qualys data leaving the browser. The extension sends nothing anywhere.
- The replay clicking something other than what you clicked, in a way that changes data (for example a delete or ignore button instead of a link)
- Another extension or a web page sending messages that the extension acts on

## Out of scope

- Problems in Qualys itself. Report those to Qualys.
- Ctrl+click on a control that isn't a link, which then runs that control in the new tab. This is a known limit, listed in the README.
