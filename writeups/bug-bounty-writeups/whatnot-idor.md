# Whatnot — IDOR on Cancelled Livestreams

**Program:** Whatnot  
**Platform:** HackerOne  
**Class:** IDOR / Broken Object-Level Authorization  
**Severity:** Medium (H1 4.3, CVSS 3.0 `AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N`)  
**Status:** Duplicate

---

## Summary

The seller-hub GraphQL field `livestreamsByUserId` accepts an arbitrary `userId` and returns that seller's livestreams for any requested status. For the non-public `CANCELLED` status, the resolver did not verify that the authenticated viewer was the seller. Any authenticated account could therefore enumerate another seller's cancelled livestreams, including their UUIDs, titles, scheduled start times, thumbnails and descriptions.

Cancelled shows are not listed on the seller's public profile (which shows only upcoming shows), and their `/live/<uuid>` pages are not available without authentication. The query changes access from "you must know the random UUID" to "list every cancelled show for any seller".

The same GraphQL service correctly enforced ownership on other sensitive seller fields — `getAccountStandingOverview(userId:<seller>)` returned `Viewer unauthorized` and `getSellerCommission(sellerId:<seller>)` returned `null` — making `livestreamsByUserId` the outlier.

## Background

Whatnot's web client uses GraphQL for seller-hub pages. The "my livestreams" query is named `SellerHubGetMyLivestreams` and takes a `statuses` filter and a `userId`. It was intended for the signed-in seller's own dashboard, so it was not protected by the same public-only restrictions as the storefront profile query.

The seller's numeric `userId` is public: resolving a seller username via `getUser(username:)` returns a global id whose numeric part is accepted directly by `livestreamsByUserId`.

## Root Cause

- `livestreamsByUserId` trusted the caller-supplied `userId` without comparing it to the authenticated viewer's id when non-public statuses were requested.
- Authorization appears to have been applied at the field/resolver level for other seller-hub fields, but not for this resolver, and not per status value.
- The public profile query only exposes upcoming shows; the seller-hub query exposed `CANCELLED` shows to any authenticated account.

## How It Was Found

1. Intercepted the seller-hub GraphQL traffic while signed in with an ordinary owned account.
2. Observed operations that took a `userId`/`sellerId` in variables and compared how the server resolved ownership for each.
3. Changed the `userId` in `livestreamsByUserId` to a public seller's id and switched `statuses` to `CANCELLED`.
4. The response returned the seller's cancelled show nodes (UUID, title, start time, thumbnail, description).
5. Verified that the same shows were absent from the seller's public `/user/<seller>/shows` page and their `/live/<uuid>` pages were unavailable in a logged-out context.
6. Tested two independent public sellers and recorded controls (own id, no auth header, other private resolvers).

## Affected Operation (Shape)

```graphql
query SellerHubGetMyLivestreams(
  $statuses: [LiveStreamStatus!],
  $userId: ID,
  $first: Int,
  $after: String
) {
  livestreamsByUserId(
    statuses: $statuses
    userId: $userId
    first: $first
    after: $after
    sortKey: START_TIME
  ) {
    edges {
      node {
        id
        title
        description
        status
        startTime
        thumbnail { id url }
        primaryShowFormatTag { id name }
      }
    }
    pageInfo { hasNextPage endCursor }
  }
}
```

Request variables for the exploit:

```json
{"statuses":["CANCELLED"],"userId":"<seller numeric id>","first":5,"after":null}
```

The web client authenticates its GraphQL calls with the session cookie plus the app's own `authorization: Cookie` sentinel header (or a bearer token, if intercepted from the app). The test account only needed normal user privileges.

## Reproduction (Redacted)

1. Sign in to the program web app with any owned account (a normal buyer account is sufficient).
2. Resolve a public seller username to its numeric user id (the API returns a global id containing the numeric id).
3. Send the `SellerHubGetMyLivestreams` operation with:
   - `statuses: ["CANCELLED"]`
   - `userId: "<victim seller numeric id>"`
4. **Observed:** `200` response containing `CANCELLED` livestream nodes belonging to the seller, with UUID, title, start time, thumbnail and description (when set).
5. Open the seller's public shows page: cancelled shows are **not** listed (only upcoming shows).
6. Open the returned `/live/<uuid>` URL while logged out: the page is not available without authentication.

## Controls Verified

| Query | Result |
|---|---|
| Same query with own user id | Empty list |
| Same query without authentication/authorization | `null` |
| `getAccountStandingOverview(userId: <other seller>)` | Unauthorized / `null` |
| `getSellerCommission(sellerId: <other seller>)` | `null` |
| `statuses: ["CREATED"]` for another seller | Public upcoming shows (also on profile) |

The `CREATED`/upcoming status is intentionally public; the issue is specifically the non-public cancelled state.

## Impact

An authenticated attacker can enumerate, for any seller:

- UUIDs of cancelled livestreams,
- titles and descriptions (when set),
- scheduled start times and thumbnails.

This can reveal unreleased show plans, event schedules, or business information a seller chose not to publish. No PII, payment data, private messages, or state-changing operations were accessed. Impact is confidentiality-only and low/medium.

## Recommended Fix

- In the `livestreamsByUserId` resolver, treat non-public statuses (`CANCELLED`, potentially `STOPPED`) as owner-only: require the viewer to be the seller, or ignore the supplied `userId` and resolve against the session user for seller-hub queries.
- Authorize per status rather than relying on field-level visibility; expose only public statuses to other viewers.
- Split the seller-hub "my livestreams" query from any public seller-profile query so the seller-hub field cannot be called with another seller's id.
- Add a regression test: user A calling `livestreamsByUserId(userId: B, statuses:["CANCELLED"])` must get an authorization error or empty result.

## Lessons / Defensive Notes

- GraphQL IDOR testing is easiest when comparing sibling resolvers: if some enforce ownership and one does not, the outlier is worth probing.
- Filters like `statuses: ["CANCELLED"]` can expose non-public state even when the object id looks random; authorization must consider the requested state.
- Always test both authenticated and unauthenticated variants and include public/non-public comparisons as controls.

> **Redacted:** seller identifiers, usernames, show titles/UUIDs, thumbnails, exact hostnames/headers beyond the generic operation shape, and report metadata/captures. Status: duplicate.
