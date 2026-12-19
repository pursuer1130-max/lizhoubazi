"""Offline observable checks; run: python -X utf8 tests/test_calculations.py."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('divination',ROOT/'codex-plugin/skills/guanxiang-divination/scripts/divination.py')
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def birth(value='2005-12-23T08:37:00',**overrides):
    result = dict(method='bazi',calendar='solar',birth=value,time_precision='minute',birth_city='北京',
                  utc_offset='+08:00',dst_minutes=0,time_basis='civil_standard',sect=2)
    result.update(overrides)
    return result


class CalculationTests(unittest.TestCase):
    def test_upstream_known_four_pillars(self):
        # Source: 6tail/lunar-python test/EightCharTest.py test_gan_zhi.
        p = d.calculate(birth())['data']['pillars']
        self.assertEqual([p[k]['ganzhi'] for k in ('year','month','day','hour')],['乙酉','戊子','辛巳','壬辰'])

    def test_second_known_date(self):
        p = d.calculate(birth('2022-08-28T01:50:00'))['data']['pillars']
        self.assertEqual([p[k]['ganzhi'] for k in ('year','month','day','hour')],['壬寅','戊申','癸丑','癸丑'])

    def test_late_zi_matches_upstream(self):
        p = d.calculate(birth('1988-02-15T23:30:00'))['data']['pillars']
        self.assertEqual([p[k]['ganzhi'] for k in ('year','month','day','hour')],['戊辰','甲寅','庚子','戊子'])

    def test_day_sect_changes_at_late_zi(self):
        a = d.calculate(birth('1988-02-15T23:30:00',sect=1))['data']
        b = d.calculate(birth('1988-02-15T23:30:00',sect=2))['data']
        self.assertNotEqual(a['pillars']['day']['ganzhi'],b['pillars']['day']['ganzhi'])
        self.assertEqual(a['pillars']['hour']['ganzhi'],b['pillars']['hour']['ganzhi'])

    def test_dst_normalizes_once(self):
        a = d.calculate(birth('1990-05-17T11:30:00',dst_minutes=60))['data']
        b = d.calculate(birth('1990-05-17T10:30:00'))['data']
        self.assertEqual(a['pillars'],b['pillars'])
        self.assertEqual(a['normalized_standard_time'],'1990-05-17T10:30:00')

    def test_lichun_transition_is_not_lunar_new_year(self):
        a = d.calculate(birth('2024-02-04T10:00:00'))['data']['pillars']
        b = d.calculate(birth('2024-02-04T20:00:00'))['data']['pillars']
        self.assertEqual(a['year']['ganzhi'],'癸卯')
        self.assertEqual(b['year']['ganzhi'],'甲辰')
        self.assertNotEqual(a['month']['ganzhi'],b['month']['ganzhi'])

    def test_no_gender_does_not_invent_luck_cycles(self):
        self.assertNotIn('luck_cycles',d.calculate(birth())['data'])

    def test_date_only_has_no_invented_time_or_luck_cycles(self):
        result = d.calculate(birth('2005-12-23',time_precision='unknown',gender_convention='male'))['data']
        self.assertEqual(result['input_clock'],'2005-12-23')
        self.assertNotIn('normalized_standard_time',result)
        self.assertNotIn('luck_cycles',result)
        self.assertNotIn('candidates',result)
        self.assertEqual({k:v['ganzhi'] for k,v in result['pillars'].items()},
                         {'year':'乙酉','month':'戊子','day':'辛巳'})

    def test_date_only_lichun_keeps_only_common_day(self):
        result = d.calculate(birth('2024-02-04',time_precision='unknown'))['data']
        self.assertEqual(set(result['pillars']),{'day'})
        before, after = result['candidates']
        edge = before['end_standard_time_exclusive']
        self.assertEqual(edge,after['start_standard_time'])
        self.assertEqual(edge,'2024-02-04T16:27:07')
        for interval, instant, year in [(before,'2024-02-04T16:27:06','癸卯'),(after,edge,'甲辰')]:
            pillars = d.calculate(birth(instant,time_precision='second'))['data']['pillars']
            del pillars['hour']
            self.assertEqual(pillars['year']['ganzhi'],year)
            self.assertEqual(interval['pillars'],pillars)

    def test_date_only_late_zi_and_lichun_can_both_split_a_day(self):
        result = d.calculate(birth('2024-02-04',time_precision='unknown',sect=1))['data']
        self.assertEqual(result['pillars'],{})
        morning, afternoon, late = result['candidates']
        self.assertEqual(morning['end_standard_time_exclusive'],afternoon['start_standard_time'])
        self.assertEqual(afternoon['end_standard_time_exclusive'],'2024-02-04T23:00:00')
        self.assertEqual(late['start_standard_time'],'2024-02-04T23:00:00')
        self.assertEqual(late['end_standard_time_exclusive'],'2024-02-05T00:00:00')
        self.assertNotEqual(afternoon['pillars']['day'],late['pillars']['day'])

    def test_date_only_dst_can_change_day_and_dependent_ten_gods(self):
        result = d.calculate(birth('1990-05-17',time_precision='unknown',dst_minutes=60))['data']
        early, rest = result['candidates']
        self.assertEqual(early['start_standard_time'],'1990-05-16T23:00:00')
        self.assertEqual(rest['start_standard_time'],'1990-05-17T00:00:00')
        self.assertEqual(rest['end_standard_time_exclusive'],'1990-05-17T23:00:00')
        self.assertEqual(set(result['pillars']),{'year','month'})
        for key in ('year','month'):
            self.assertIn('ganzhi',result['pillars'][key])
            self.assertNotIn('stem_ten_god',result['pillars'][key])
            self.assertNotIn('branch_ten_gods',result['pillars'][key])

    def test_date_only_year_limits_and_non_month_changing_term(self):
        for day in ('1901-01-01','2099-12-31','2024-03-20'):
            with self.subTest(day=day):
                result = d.calculate(birth(day,time_precision='unknown'))['data']
                self.assertEqual(set(result['pillars']),{'year','month','day'})

    def test_optional_luck_cycles_are_ordered(self):
        cycles = d.calculate(birth(gender_convention='female'))['data']['luck_cycles']['cycles']
        self.assertEqual(len(cycles),8)
        self.assertTrue(all(b['start_year']==a['start_year']+10 for a,b in zip(cycles,cycles[1:])))

    def test_rejects_unavailable_precision_timezone_and_invalid_dates(self):
        cases = [birth(time_precision='unknown'),birth(utc_offset='-05:00'),birth(calendar='lunar'),
                 birth(dst_minutes=None),birth(time_basis='true_solar'),birth('2005-02-30T08:00:00'),
                 birth('1899-01-01T08:00:00'),birth(gender_convention='guess'),birth(sect=True),
                 birth('2005-12-23'),birth('2023-02-29',time_precision='unknown'),birth(birth_city='未知'),
                 birth('1901-01-01',time_precision='unknown',dst_minutes=60),
                 birth('0001-01-01T00:00:00',dst_minutes=60)]
        for case in cases:
            with self.subTest(case=case),self.assertRaises(ValueError):
                d.calculate(case)

    def test_all_static_hexagrams_keep_bits_and_number_unique(self):
        numbers=[]
        for n in range(64):
            bits=[(n>>i)&1 for i in range(6)]
            r=d.calculate({'method':'liuyao','lines':[7 if b else 8 for b in bits]})['data']
            self.assertEqual(r['base'],r['changed'])
            self.assertEqual(r['base']['lines_bottom_to_top'],bits)
            self.assertEqual(r['moving_lines'],[])
            numbers.append(r['base']['number'])
        self.assertEqual(sorted(numbers),list(range(1,65)))

    def test_qian_to_kun_all_moving(self):
        r=d.calculate({'method':'liuyao','lines':[9]*6})['data']
        self.assertEqual((r['base']['number'],r['changed']['number']),(1,2))
        self.assertEqual(r['moving_lines'],[1,2,3,4,5,6])

    def test_ji_ji_and_wei_ji(self):
        self.assertEqual(d.hexagram([1,0,1,0,1,0])['number'],63)
        self.assertEqual(d.hexagram([0,1,0,1,0,1])['number'],64)

    def test_meihua_remainder_zero_and_moving_position(self):
        r=d.calculate({'method':'meihua','numbers':[8,8,6]})['data']
        self.assertEqual(r['base']['number'],2)
        self.assertEqual(r['moving_lines'],[6])
        self.assertEqual(r['changed']['number'],23)
        self.assertEqual(r['body']['trigram'],'坤')

    def test_meihua_known_case(self):
        r=d.calculate({'method':'meihua','numbers':[12,25,9]})['data']
        self.assertEqual(r['base']['number'],34)
        self.assertEqual(r['changed']['number'],54)
        self.assertEqual(r['mutual']['number'],43)
        self.assertEqual(r['body']['trigram'],'震')
        self.assertEqual(r['use']['trigram'],'乾')

    def test_rejects_bad_lines_numbers_and_method(self):
        cases=[{'method':'liuyao','lines':[7]*5}, {'method':'liuyao','lines':[7]*5+[True]},
               {'method':'liuyao','lines':[10]*6},{'method':'meihua','numbers':[0,1,2]},
               {'method':'meihua','numbers':[True,1,2]},{'method':[]},[],{'method':'ziwei'}]
        for case in cases:
            with self.subTest(case=case),self.assertRaises(ValueError):
                d.calculate(case)


class CommandLineTests(unittest.TestCase):
    @staticmethod
    def run_tool(*args, raw=b''):
        return subprocess.run([sys.executable, d.__file__, *args], input=raw,
                              capture_output=True, timeout=15)

    def test_stdin_and_file_return_identical_utf8_json(self):
        path = ROOT / 'examples' / '八字输入示例.json'
        file_call = self.run_tool('--input',str(path))
        stdin_call = self.run_tool('--input','-', raw=path.read_text(encoding='utf-8-sig').encode('utf-8-sig'))
        for call in (file_call,stdin_call):
            self.assertEqual(call.returncode,0,call.stderr)
            self.assertEqual(call.stderr,b'')
            self.assertEqual(json.loads(call.stdout.decode('utf-8'))['data']['birth_city'],'北京')
        self.assertEqual(file_call.stdout,stdin_call.stdout)

    def test_cli_rejects_ambiguous_or_invalid_input_with_json_error(self):
        cases = [b'', b'\xff', b'null', b'{"method":"meihua","numbers":[true,2,3]}',
                 b'{"method":"meihua","numbers":[1,2,3],"numbers":[4,5,6]}',
                 b'{"method":"meihua","numbers":[1,2,3],"focus":NaN}']
        for raw in cases + [None]:
            with self.subTest(raw=raw):
                call = self.run_tool() if raw is None else self.run_tool('--input','-',raw=raw)
                self.assertEqual(call.returncode,2)
                self.assertEqual(call.stdout,b'')
                error = json.loads(call.stderr.decode('utf-8'))
                self.assertEqual(error['status'],'error')
                self.assertTrue(error['message'])


if __name__=='__main__':
    unittest.main(verbosity=2)
