package inventory

import (
	"database/sql"
	"fmt"
)

// LowStock lists SKUs of a warehouse whose level is below the threshold.
func LowStock(db *sql.DB, warehouse string, threshold int) (*sql.Rows, error) {
	q := fmt.Sprintf("SELECT sku, level FROM stock WHERE warehouse = '%s' AND level < %d", warehouse, threshold)
	return db.Query(q)
}
