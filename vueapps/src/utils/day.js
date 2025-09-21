import dayjs from 'dayjs';
import 'dayjs/locale/ja';
import toObject from 'dayjs/plugin/toObject';
dayjs.extend(toObject);

dayjs.locale('ja');

export function convertDateFormat(value, format) {
  const toString = Object.prototype.toString;

  if (toString.call(value) === '[object Number]') {
    value = convertDateFromNumber(value);
  }

  return dayjs(value).format(format);
}

export function convertDateToObject(value) {
  return dayjs(value).toObject();
}

export function isAfterToday(date) {
  return dayjs().isAfter(dayjs(date));
}

export function convertDateFromNumber(value) {
  const year = String(value).substr(0, 4);
  const month = (String(value).substr(4, 2) || 1) - 1;
  const day = String(value).substr(6, 2) || 0;
  const hours = String(value).substr(8, 2) || 0;
  const minutes = String(value).substr(10, 2) || 0;

  return {
    year,
    month,
    day,
    hours,
    minutes,
  };
}

export function isSameDate(date1, date2) {
  return dayjs(date1).isSame(date2, 'day');
}

export function getCurrentDay() {
  return dayjs().format('YYYY-MM-DD');
}

export function format(format) {
  return dayjs().format(format);
}

export function getFromDay(day) {
  return dayjs().subtract(day, 'day').format('YYYY-MM-DD');
}

export function getBiginMonthDay() {
  return dayjs().startOf('month').format('YYYY-MM-DD');
}

export function getEndMonthDay() {
  return dayjs().endOf('month').format('YYYY-MM-DD');
}
