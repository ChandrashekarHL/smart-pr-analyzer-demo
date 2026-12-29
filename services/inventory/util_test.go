package inventory

import "testing"

func TestTotalStock(t *testing.T) {
	s := NewStore()
	s.Add("sku-1", 3)
	s.Add("sku-2", 4)
	s.get_total()
}
