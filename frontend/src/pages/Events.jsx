import { useSearch } from 'wouter';
import EventTable from '../components/EventTable';

export default function Events() {
  const search = useSearch();
  const params = new URLSearchParams(search);
  const filter = params.get('filter') ?? 'all';
  const status = params.get('status') ?? 'all';

  return <EventTable initialFilter={filter} initialStatus={status} />;
}
