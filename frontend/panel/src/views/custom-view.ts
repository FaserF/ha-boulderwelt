import { html, type TemplateResult } from "lit";
import {
  type AutoOverviewState,
  fmtNumber,
  fmtPercent,
  fmtRelative,
  fmtValue,
  type HaRepoMeta,
  type OverviewHassApi,
  renderAsyncView,
  renderStandardPanel,
  type StandardPanelDiagnosticItem,
  type StandardPanelHealthItem,
  type StandardPanelKpi,
  type StandardPanelOptions,
} from "@faserf/ha-ui";

export type StdSection = NonNullable<StandardPanelOptions["activeSection"]>;

export interface StandardViewCallbacks {
  activeSection: StdSection;
  onSectionChange: (section: StdSection) => void;
  onRefresh: () => void;
}

interface HassEntityState {
  entity_id: string;
  state: string;
  last_updated?: string;
  attributes?: Record<string, unknown>;
}

function getDomainEntities(
  hass: OverviewHassApi | undefined,
  domain: string,
): HassEntityState[] {
  const states = (hass as { states?: Record<string, HassEntityState> } | undefined)?.states ?? {};
  const token = domain.toLowerCase();
  return Object.values(states).filter((s) => s.entity_id.toLowerCase().includes(token));
}

function mapHealthStatus(state: string): StandardPanelHealthItem["status"] {
  const v = state.toLowerCase();
  if (v === "unavailable" || v === "unknown" || v === "error") return "err";
  if (v === "on" || v === "high" || v === "crowded") return "warn";
  return "ok";
}

export function buildBoulderweltSummary(hass: OverviewHassApi | undefined, overview: AutoOverviewState) {
  const entities = getDomainEntities(hass, "boulderwelt");
  const occSensors = entities.filter((e) => e.entity_id.startsWith("sensor."));
  const numericVals = occSensors
    .map((e) => Number.parseFloat(e.state))
    .filter((n) => Number.isFinite(n) && n >= 0 && n <= 100);
  const avgOccupancy = numericVals.length
    ? numericVals.reduce((a, b) => a + b, 0) / numericVals.length
    : null;
  const busyGyms = entities.filter(
    (e) => e.entity_id.startsWith("binary_sensor.") && e.state === "on",
  ).length;
  const sortedUpdates = entities
    .map((e) => e.last_updated)
    .filter((t): t is string => Boolean(t))
    .sort();
  const latestUpdate = sortedUpdates[sortedUpdates.length - 1];

  return {
    entities,
    deviceCount: Object.keys(overview.devices ?? {}).length,
    avgOccupancy,
    busyGyms,
    latestUpdate,
  };
}

export function renderCustomView(
  meta: HaRepoMeta,
  hass?: OverviewHassApi,
  overview?: AutoOverviewState,
  callbacks?: StandardViewCallbacks,
): TemplateResult {
  const state: AutoOverviewState = overview ?? { loading: false, error: "", entities: [], devices: {}, query: "", platformFilter: "all", expandedEntityIds: {} };
  const activeSection: StdSection = callbacks?.activeSection ?? "status";
  const summary = buildBoulderweltSummary(hass, state);

  return html`
    <div class="ha-tab-enter std-view-wrap">
      ${renderAsyncView(
        {
          loading: state.loading,
          error: state.error || undefined,
          data: { summary },
          isEmpty: () => false,
          errorHeading: "Unable to load Boulderwelt data",
          retryLabel: "Retry",
        },
        {
          skeletonCount: 4,
          onRetry: () => callbacks?.onRefresh(),
          renderData: ({ summary: s }: { summary: typeof summary }) => {
            const kpis: StandardPanelKpi[] = [
              {
                id: "gyms",
                label: "Tracked Entities",
                value: fmtNumber(s.entities.length),
                sub: `${fmtNumber(s.deviceCount)} configured gym(s)`,
              },
              {
                id: "avg-occupancy",
                label: "Average Occupancy",
                value: s.avgOccupancy !== null ? fmtPercent(s.avgOccupancy / 100) : "—",
                sub: "Current load across gyms",
                tone: s.avgOccupancy !== null && s.avgOccupancy >= 80 ? "warn" : "ok",
              },
              {
                id: "busy",
                label: "High Occupancy Alerts",
                value: fmtNumber(s.busyGyms),
                sub: s.busyGyms > 0 ? "Crowded gym threshold reached" : "Normal crowd levels",
                tone: s.busyGyms > 0 ? "warn" : "ok",
              },
              {
                id: "updated",
                label: "Last Update",
                value: s.latestUpdate ? fmtRelative(s.latestUpdate) : "—",
                sub: "Cloud polling status",
              },
            ];

            const health: StandardPanelHealthItem[] = s.entities.map((e: HassEntityState) => ({
              id: e.entity_id,
              label: String(e.attributes?.friendly_name ?? e.entity_id),
              status: mapHealthStatus(e.state),
              detail: `${e.entity_id} · ${fmtValue(e.state)}`,
              updatedAt: e.last_updated,
            }));

            const diagnostics: StandardPanelDiagnosticItem[] = [
              { label: "Domain", value: meta.domain },
              { label: "Version", value: meta.version },
              { label: "Entities", value: s.entities.length },
              { label: "Devices", value: s.deviceCount },
              { label: "Average Occupancy", value: s.avgOccupancy !== null ? fmtPercent(s.avgOccupancy / 100) : "—" },
              { label: "High Occupancy Alerts", value: s.busyGyms },
              { label: "Last Updated", value: s.latestUpdate ? fmtRelative(s.latestUpdate) : "—" },
            ];

            return renderStandardPanel({
              title: meta.name,
              subtitle: "Live climbing gym occupancy, crowding alerts, and polling health",
              version: meta.version,
              githubRepo: meta.githubRepo || "FaserF/ha-boulderwelt",
              activeSection,
              onSectionChange: callbacks?.onSectionChange,
              onRefresh: callbacks?.onRefresh,
              kpis,
              health,
              diagnostics,
              configContent: html`
                <div class="ha-std-card">
                  <p class="std-config-copy">
                    Manage your selected Boulderwelt location and polling interval in Home Assistant integration options.
                  </p>
                  <div class="std-config-actions">
                    <a class="std-link-btn" href="/config/integrations/integration/boulderwelt">
                      Open Integration Settings
                    </a>
                  </div>
                </div>
              `,
              aboutContent: html`
                <p class="std-config-copy">
                  Monitors real-time Boulderwelt occupancy sensors and high-occupancy binary alerts directly in Home Assistant.
                </p>
              `,
            });
          },
        },
      )}
    </div>
  `;
}
