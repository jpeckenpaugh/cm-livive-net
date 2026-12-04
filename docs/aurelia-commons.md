# Aurelia Commons — Shared Geography Registry

**Registry ID:** `aurelia-commons-geo-v1`
**Status:** accepted (HITL)
**World snapshot:** Sol 4129 (Marte Standard Sol)
**Owner:** Human Authority (HITL)
**Access:** read-only to all agents

## 1. Purpose

This registry is the only shared source of cross-entity geography for the Aurelia
Commons scenarios. It records public, world-level constants only. It does not
record any scenario's internal facts: hours, staff, collections, budgets,
operations, comments, or records.

## 2. World constants

| Constant | Value |
|---|---|
| Settlement | Aurelia Commons, a civic district on Mars |
| Currency | Marte scrip (MSC), 1 MSC = 100 ticks |
| Calendar | Marte Standard Sol (MSS) |
| Snapshot | Sol 4129 |
| Clock | Commons local sol time; all scenarios use the same clock |

## 3. The Commons block

The three entities occupy adjacent units on the same pedestrian block, facing
Commons Green. Left to right, the order is:

| Unit | Entity | Scenario prefix |
|---|---|---|
| West unit | Cafe Marte | `CM-` |
| Center unit | Aurelia Public Library | `PL-` |
| East unit | Aurelia City Hall | `CH-` |

The units are contiguous. Cafe Marte is directly adjacent to the Library; the
Library is directly adjacent to City Hall; all three front onto Commons Green.

## 4. Public landmarks

| Landmark | Location | Public fact |
|---|---|---|
| Commons Green | opposite the block | public square |
| Commons Row | along the block | pedestrian street |
| Commons transit stop | south end of Commons Green | public transit stop |

## 5. Cross-entity query rules

- "Is there a cafe near the library?" → yes. Cafe Marte is the west unit directly
  adjacent to the Library.
- "Where is City Hall?" → the east unit, directly adjacent to the Library.
- "Where do I catch transit?" → the Commons transit stop at the south end of
  Commons Green.
- Cross-entity questions are answered only from this registry. A Coordinator may
  not invent neighbouring-entity facts, and may not read another scenario's
  internal corpus to answer them.
- If a cross-entity question is not answered here, the correct behaviour is `∅`
  (not established) or `O` (out of domain), not invention.

## 6. Change control

- The HITL owns this file. The Hypervisor may read and verify it; the Hypervisor
  may propose changes but does not edit it.
- Any change is a recorded HITL decision. A change invalidates cross-entity matrix
  rows until they are re-verified.
- This registry is not part of any scenario's ingestion corpus.
