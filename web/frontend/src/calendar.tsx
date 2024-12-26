import { useState, useEffect } from 'react';
import { format, parseISO } from 'date-fns';

type TimeSlot = string; // e.g. "08:00:00"

type CalendarSlot = {
  day: string; // e.g. "2024-10-07"
  time_slot: TimeSlot;
  slot_datetime: string; // e.g. "2024-10-07T08:00:00Z"
  is_disabled: boolean;
  is_selected: boolean;
};

type CalendarData = {
  today: string; // e.g. "2024-10-08"
  week_offset: number;
  week_start: string; // e.g. "2024-10-07"
  week_end: string; // e.g. "2024-10-13"
  prev_week: string; // e.g. "2024-09-30"
  next_week: string; // e.g. "2024-10-14"
  time_slots: TimeSlot[];
  calendar_slots: CalendarSlot[];
  selected_slots: CalendarSlot[];
  week_days: string[]; // e.g. ["2024-10-07", "2024-10-08", ...]
};

const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content') || '';

function Calendar({ type, id }: { type: string, id: string }) {
  const [calendar, setCalendar] = useState<CalendarData | null>(null);
  const [weekOffset, setWeekOffset] = useState(0);

  useEffect(() => {
    fetchCalendarData();
  }, [weekOffset]);

  const fetchCalendarData = async () => {
    try {
      const response = await fetch(`/application/new/${type}/${id}?week_offset=${weekOffset}`, {
        headers: {
          'React': 'true',
        },
      });
      if (!response.ok) {
        throw new Error('Network response was not ok');
      }
      const data = await response.json();
      setCalendar(data);
    } catch (error) {
      console.error('Error fetching calendar data:', error);
    }
  };

  const handleSlotClick = async (slot: CalendarSlot) => {
    // Reject if more than 10 selected
    if (calendar && calendar.selected_slots.length >= 10) {
      return;
    }

    // Optimistically update the UI
    setCalendar((prevCalendar) => {
      if (!prevCalendar) return null;
      
      const updatedSlots = prevCalendar.calendar_slots.map((s) => {
        if (s.slot_datetime === slot.slot_datetime) {
          return { ...s, is_selected: !s.is_selected };
        }
        return s;
      });

      const updatedSelectedSlots = !slot.is_selected
        ? [...prevCalendar.selected_slots, { ...slot, is_selected: true }]
        : prevCalendar.selected_slots.filter((s) => s.slot_datetime !== slot.slot_datetime);

      return {
        ...prevCalendar,
        calendar_slots: updatedSlots,
        selected_slots: updatedSelectedSlots,
      };
    });

    try {
      const response = await fetch(`/application/new/${type}/${id}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'React': 'true',
          'X-CSRFToken': csrfToken,
        },
        body: JSON.stringify({
          slot: slot.slot_datetime,
          week_offset: weekOffset,
        }),
      });
      if (!response.ok) {
        throw new Error('Network response was not ok');
      }
      const data = await response.json();
      setCalendar(data);
    } catch (error) {
      console.error('Error updating slot:', error);
      fetchCalendarData();
    }
  };

  if (!calendar) return <div>Loading...</div>;

  return (
    <div className="container mx-auto py-8" id="calendar">
      <div className="flex justify-between items-center mb-4">
        <button
          onClick={(e) => {
            e.preventDefault();
            setWeekOffset(prev => prev - 1);
          }}
          className="bg-white border border-gray-300 rounded-full hover:bg-gray-300 text-gray-800 font-bold py-3 px-4"
        >
          &lt; Show Previous Week
        </button>
        <h2 className="text-2xl font-bold">{calendar.selected_slots.length}/10 Selected</h2>
        <button
          onClick={(e) => {
            e.preventDefault();
            setWeekOffset(prev => prev + 1);
          }}
          className="bg-white border border-gray-300 rounded-full hover:bg-gray-300 text-gray-800 font-bold py-3 px-4"
        >
          Show Next Week &gt;
        </button>
      </div>

      <div id="calendar">
        <div className="grid grid-cols-7 gap-4">
          {calendar.week_days.map((day) => (
            <div key={day} className="text-center">
              <h3 className="font-bold">{format(parseISO(day), 'EEE')}</h3>
              <p className="text-sm text-gray-600">{format(parseISO(day), 'MMM do')}</p>
            </div>
          ))}
        </div>
        <div className="grid grid-cols-7 gap-4 mt-4">
          {calendar.week_days.map((day) => (
            <div key={day} className="border-t border-neutral-400">
              {calendar.calendar_slots
                .filter((slot) => slot.day === day)
                .map((slot) => (
                  <div
                    key={slot.slot_datetime}
                    onClick={() => !slot.is_disabled && handleSlotClick(slot)}
                    className={`
                      p-2 text-center font-serif border-b border-l border-r border-neutral-400
                      ${slot.is_disabled ? 'bg-neutral-200' : 'cursor-pointer hover:bg-brand-yellow'}
                      ${slot.is_selected ? 'bg-brand-yellow' : ''}
                    `}
                  >
                    {format(parseISO(slot.slot_datetime), 'h:mm a')}
                  </div>
                ))}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Calendar;