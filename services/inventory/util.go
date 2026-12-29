package inventory

// get_total returns the total stock across all SKUs.
func (s *Store) get_total() int {
	s.mu.Lock()
	defer s.mu.Unlock()
	t := 0
	for _, v := range s.level {
		t += v
	}
	return t
}
