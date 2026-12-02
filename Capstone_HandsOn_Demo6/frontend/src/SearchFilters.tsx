import React from 'react'

interface SearchFiltersProps {
  search: string
  status: string
  deviceType: string
  onSearchChange: (search: string) => void
  onStatusChange: (status: string) => void
  onDeviceTypeChange: (deviceType: string) => void
  onClearFilters: () => void
}

export const SearchFilters: React.FC<SearchFiltersProps> = ({
  search,
  status,
  deviceType,
  onSearchChange,
  onStatusChange,
  onDeviceTypeChange,
  onClearFilters
}) => {
  const hasActiveFilters = search || status !== 'all' || deviceType !== 'all'

  return (
    <div className="search-filters-container">
      <div className="search-box">
        <input
          type="text"
          placeholder="Search by device name or IP address..."
          value={search}
          onChange={(e) => onSearchChange(e.target.value)}
          className="search-input"
        />
      </div>

      <div className="filters-row">
        <div className="filter-group">
          <label>Status</label>
          <select
            value={status}
            onChange={(e) => onStatusChange(e.target.value)}
            className="filter-select"
          >
            <option value="all">All</option>
            <option value="online">Online</option>
            <option value="offline">Offline</option>
          </select>
        </div>

        <div className="filter-group">
          <label>Device Type</label>
          <select
            value={deviceType}
            onChange={(e) => onDeviceTypeChange(e.target.value)}
            className="filter-select"
          >
            <option value="all">All</option>
            <option value="router">Router</option>
            <option value="switch">Switch</option>
            <option value="server">Server</option>
          </select>
        </div>

        {hasActiveFilters && (
          <button
            className="btn-clear-filters"
            onClick={onClearFilters}
            title="Clear all filters"
          >
            Clear Filters
          </button>
        )}
      </div>
    </div>
  )
}
