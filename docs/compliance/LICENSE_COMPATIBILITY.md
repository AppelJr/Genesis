# License compatibility and provenance status

**Audit status: INCOMPLETE — NOT LEGAL CLEARANCE**

## Genesis repository facts

- No root `LICENSE` file exists on `main`.
- `LICENSES/SOVEREIGNTY-LICENSE-2.2.2.md` is a release candidate. Its text says it is not effective until the ownership manifest is verified and publication is approved.
- `provenance/ownership-manifest.json`: licensor is null; `authority_verified=false`; `covered_materials=[]`; all repository contents are excluded pending file-level authorship, ownership, contribution, and upstream-license review.
- `provenance/license-integrity.json`: SHA3-512 digest matches the exact license artifact bytes; byte length is 22,793 UTF-8 bytes. This proves file integrity only, not authorship, ownership, or legal effectiveness.
- Third-party inventory remains `NOT_AUDITED`; commercial authorization remains disabled.
- The repository has no declared runtime dependency manifest. The new CI workflow installs pytest as a CI-only test dependency; that does not make pytest a Genesis runtime dependency.

## Compatibility boundary

The draft Sovereignty License does not currently establish an effective grant over Genesis files. No rights are inferred from repository ownership, commit access, or the AppelJr GitHub account. Imported or contributed material remains excluded until its rights are established.

Do not add a root license or publish a package under an assumed license until the lawful licensor, covered materials, and upstream exclusions are verified. A license digest is an integrity receipt, not proof of ownership or permission.

## Required before release or commercial use

1. Identify the lawful licensor and retain documentary evidence of authority.
2. Complete file-level authorship and contributor review, including imported archives and copied specifications.
3. Inventory all runtime, test, build, optional, and transitive dependencies and preserve notices.
4. Define exact covered-materials and excluded-materials lists.
5. Select a root distribution license consistent with the proven rights and intended downstream use.
6. Complete and approve the commercial schedule if commercial exploitation is intended.
7. Obtain qualified legal review for the actual distribution and jurisdiction.

This document is a technical provenance and compatibility record, not legal advice or a legal opinion.
