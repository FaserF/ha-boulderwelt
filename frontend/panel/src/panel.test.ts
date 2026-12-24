import { describe, expect, it } from "vitest";
import { resolveInitialPanelRoute } from "@faserf/ha-ui";
import { buildBoulderweltSummary } from "./views/custom-view";

describe("ha-boulderwelt", () => {
  it("resolves initial panel route", () => {
    expect(resolveInitialPanelRoute({ startTab: "overview" }, "")).toEqual({
      tab: "overview",
      sysTab: "config",
    });
  });

  it("computes occupancy summary from hass states", () => {
    const summary = buildBoulderweltSummary(
      {
        states: {
          "sensor.boulderwelt_munich_occupancy": {
            entity_id: "sensor.boulderwelt_munich_occupancy",
            state: "64",
            last_updated: "2026-12-24T12:00:00Z",
          },
          "binary_sensor.boulderwelt_munich_highly_occupied": {
            entity_id: "binary_sensor.boulderwelt_munich_highly_occupied",
            state: "off",
            last_updated: "2026-12-24T12:05:00Z",
          },
        },
      } as never,
      { loading: false, error: "", entities: [], devices: { d1: { id: "d1" } } as never, query: "", platformFilter: "all", expandedEntityIds: {} },
    );
    expect(summary.entities).toHaveLength(2);
    expect(summary.avgOccupancy).toBe(64);
    expect(summary.busyGyms).toBe(0);
    expect(summary.deviceCount).toBe(1);
  });
});
